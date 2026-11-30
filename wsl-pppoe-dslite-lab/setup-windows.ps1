[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string]$AdapterName = 'server20.0.0.10'
)

$ErrorActionPreference = 'Stop'
$switchName = 'WSL-ServerDirect'
$physical = Get-NetAdapter -Name $AdapterName
if (-not $physical.HardwareInterface -or $physical.Status -ne 'Up') {
    throw "Select a connected physical lab adapter. Current selection: $AdapterName"
}
$switch = Get-HnsNetwork | Where-Object Name -eq $switchName
if ($switch -and ($switch.Type -ne 'Transparent' -or $switch.NetworkAdapterName -ne $AdapterName)) {
    throw "$switchName is already assigned to a different adapter."
}

$config = Join-Path $env:USERPROFILE '.wslconfig'
$before = if (Test-Path -LiteralPath $config) { [IO.File]::ReadAllText($config) } else { '' }
$settings = [ordered]@{ networkingMode = 'bridged'; vmSwitch = $switchName; dhcp = 'false'; ipv6 = 'true' }
$section = [regex]::new('(?ims)^(\[wsl2\][ \t]*\r?\n)(.*?)(?=^\[|\z)')
$match = $section.Match($before)
if ($match.Success) {
    $body = $match.Groups[2].Value
    foreach ($setting in $settings.GetEnumerator()) {
        $line = "$($setting.Key)=$($setting.Value)"
        $pattern = [regex]::new("(?im)^[ \t]*$($setting.Key)[ \t]*=[^\r\n]*")
        if ($pattern.IsMatch($body)) { $body = $pattern.Replace($body, $line) }
        else { $body = $body.TrimEnd() + "`r`n$line`r`n" }
    }
    $after = $before.Substring(0, $match.Index) + $match.Groups[1].Value +
        $body.TrimEnd() + "`r`n`r`n" + $before.Substring($match.Index + $match.Length)
} else {
    $lines = $settings.GetEnumerator() | ForEach-Object { "$($_.Key)=$($_.Value)" }
    $after = ($before.TrimEnd() + "`r`n`r`n[wsl2]`r`n" + ($lines -join "`r`n") + "`r`n").TrimStart("`r", "`n")
}

if (-not $PSCmdlet.ShouldProcess($AdapterName, 'Connect the dedicated HCN switch and set the lab addresses, routes and WSL bridge configuration')) {
    return
}

$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
if (-not ([Security.Principal.WindowsPrincipal]::new($identity)).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    throw 'Run the setup from an elevated PowerShell session.'
}

if (-not $switch) {
    if ((Get-NetAdapterBinding -Name $AdapterName -ComponentID vms_pp).Enabled) {
        throw "$AdapterName is already bound to an existing Hyper-V switch."
    }
    if (-not ('DirectLabNetwork' -as [type])) {
        Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public static class DirectLabNetwork
{
    [DllImport("computenetwork.dll", CharSet = CharSet.Unicode)]
    public static extern int HcnCreateNetwork(ref Guid id, string settings, out IntPtr network, out IntPtr error);
    [DllImport("computenetwork.dll")]
    public static extern int HcnCloseNetwork(IntPtr network);
}
'@
    }
    $network = @{
        Name = $switchName
        Type = 'Transparent'
        SchemaVersion = @{ Major = 2; Minor = 0 }
        Policies = @(@{ Type = 'NetAdapterName'; Settings = @{ NetworkAdapterName = $AdapterName } })
    } | ConvertTo-Json -Compress -Depth 6
    $id = [Guid]::NewGuid()
    $handle = [IntPtr]::Zero
    $errorRecord = [IntPtr]::Zero
    try {
        $result = [DirectLabNetwork]::HcnCreateNetwork([ref]$id, $network, [ref]$handle, [ref]$errorRecord)
        if ($result -ne 0) {
            $detail = [Runtime.InteropServices.Marshal]::PtrToStringUni($errorRecord)
            throw ('HcnCreateNetwork 0x{0:X8} {1}' -f $result, $detail)
        }
    } finally {
        if ($handle -ne [IntPtr]::Zero) { [void][DirectLabNetwork]::HcnCloseNetwork($handle) }
        if ($errorRecord -ne [IntPtr]::Zero) { [Runtime.InteropServices.Marshal]::FreeCoTaskMem($errorRecord) }
    }
}

$alias = "vEthernet ($AdapterName)"
$hostAdapter = $null
for ($attempt = 0; $attempt -lt 20; $attempt++) {
    $hostAdapter = Get-NetAdapter -Name $alias -ErrorAction SilentlyContinue
    if ($hostAdapter -and $hostAdapter.Status -eq 'Up') { break }
    Start-Sleep -Seconds 1
}
if (-not $hostAdapter -or $hostAdapter.Status -ne 'Up') { throw "The management adapter $alias did not come up." }

foreach ($item in @(@{IP='20.0.0.10'; Size=24}, @{IP='2002:1234::3'; Size=64})) {
    $assigned = @(Get-NetIPAddress -IPAddress $item.IP -ErrorAction SilentlyContinue)
    if ($assigned | Where-Object { $_.InterfaceIndex -ne $hostAdapter.ifIndex -or $_.PrefixLength -ne $item.Size }) {
        throw "$($item.IP) is already configured on a different interface or prefix."
    }
    if (-not $assigned) {
        New-NetIPAddress -InterfaceIndex $hostAdapter.ifIndex -IPAddress $item.IP -PrefixLength $item.Size | Out-Null
    }
}

$routes = [ordered]@{
    '20.0.0.50/32' = '20.0.0.20'
    '21.0.0.0/24' = '20.0.0.20'
    'fd42:21:100::/48' = '2002:1234::1'
    'fd42:21:200::/48' = '2002:1234::1'
    'fd42:21:300::/48' = '2002:1234::1'
}
foreach ($route in $routes.GetEnumerator()) {
    $existing = @(Get-NetRoute -DestinationPrefix $route.Key -PolicyStore ActiveStore -ErrorAction SilentlyContinue)
    if ($existing | Where-Object { $_.InterfaceIndex -ne $hostAdapter.ifIndex -or $_.NextHop -ne $route.Value }) {
        throw "A different route already exists for $($route.Key)."
    }
    if (-not $existing) {
        New-NetRoute -DestinationPrefix $route.Key -InterfaceIndex $hostAdapter.ifIndex -NextHop $route.Value -RouteMetric 5 | Out-Null
    }
    Get-NetRoute -DestinationPrefix $route.Key -InterfaceIndex $hostAdapter.ifIndex -NextHop $route.Value -PolicyStore PersistentStore |
        Select-Object DestinationPrefix, NextHop, InterfaceAlias
}

$echoRules = @(
    @{
        Name = 'WslPppoeLab-Icmp4'
        Protocol = 'ICMPv4'
        IcmpType = '8'
        LocalAddress = '20.0.0.10'
        RemoteAddress = @('20.0.0.20', '20.0.0.50', '21.0.0.0/24')
    },
    @{
        Name = 'WslPppoeLab-Icmp6'
        Protocol = 'ICMPv6'
        IcmpType = '128'
        LocalAddress = '2002:1234::3'
        RemoteAddress = @('2002:1234::1', 'fd42:21:100::/48', 'fd42:21:200::/48', 'fd42:21:300::/48')
    }
)
foreach ($echoRule in $echoRules) {
    if (-not (Get-NetFirewallRule -Name $echoRule.Name -ErrorAction SilentlyContinue)) {
        New-NetFirewallRule @echoRule -DisplayName $echoRule.Name -InterfaceAlias $alias -Direction Inbound -Action Allow | Out-Null
    }
}

if ($before -ne $after) {
    if (Test-Path -LiteralPath $config) {
        Copy-Item -LiteralPath $config -Destination ($config + '.pppoe-lab-' + (Get-Date -Format yyyyMMdd-HHmmss) + '.bak')
    }
    [IO.File]::WriteAllText($config, $after, [Text.UTF8Encoding]::new($false))
}
