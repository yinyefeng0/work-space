[CmdletBinding()]
param(
    [ValidateRange(1, 65535)]
    [int]$Port = 8080,
    [System.Net.IPAddress]$ListenAddress = '127.0.0.1',
    [switch]$Check,
    [switch]$Background
)

$ErrorActionPreference = 'Stop'

$root = $PSScriptRoot.Replace('\', '/')
$apache = "$root/runtime/Apache24"
$php = "$root/runtime/php"
$httpd = "$apache/bin/httpd.exe"
$config = "$root/httpd.conf"

if ($ListenAddress.AddressFamily -ne [System.Net.Sockets.AddressFamily]::InterNetwork) {
    throw 'Specify an IPv4 address for -ListenAddress.'
}

if (!(Test-Path -LiteralPath $httpd -PathType Leaf) -or
    !(Test-Path -LiteralPath "$php/php8apache2_4.dll" -PathType Leaf)) {
    throw 'Apache or PHP is missing. See README.md for the Windows runtime paths.'
}

$address = $ListenAddress.IPAddressToString
$bindsAll = $ListenAddress.Equals([System.Net.IPAddress]::Any)
$urlAddress = $address
if ($bindsAll) { $urlAddress = '127.0.0.1' }
$url = 'http://{0}:{1}/' -f $urlAddress, $Port

if (!$Check) {
    $httpdPath = (Get-Item -LiteralPath $httpd).FullName
    $listeners = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
    foreach ($listener in $listeners) {
        $localAddress = $listener.LocalAddress
        $coversAddress = $localAddress -eq $address -or $localAddress -eq '0.0.0.0'
        if (!$coversAddress -and !($bindsAll -and $localAddress -notlike '*:*')) { continue }

        $owner = Get-Process -Id $listener.OwningProcess -ErrorAction SilentlyContinue
        if ($coversAddress -and $owner.Path -eq $httpdPath) {
            Write-Host "Apache is already running at $url (PID: $($listener.OwningProcess))"
            return
        }

        throw ('Cannot listen on {0}:{1}. {2}:{1} is already in use (PID: {3}). Choose another port with -Port.' -f
            $address, $Port, $localAddress, $listener.OwningProcess)
    }
}

New-Item -ItemType Directory -Path "$root/data/files", "$root/data/tmp" -Force | Out-Null
$env:FILE_TRANSFER_ROOT = $root
$env:FILE_TRANSFER_PHP = $php
$env:FILE_TRANSFER_LISTEN = "${ListenAddress}:$Port"
$env:Path = "$php;$env:Path"

& $httpd -d $apache -f $config -t
if ($LASTEXITCODE -ne 0) { throw "Apache configuration check failed ($LASTEXITCODE)." }
if ($Check) { return }

if ($Background) {
    $arguments = '-d "{0}" -f "{1}"' -f $apache, $config
    $process = Start-Process -FilePath $httpd -ArgumentList $arguments -WindowStyle Hidden -PassThru
    if ($process.WaitForExit(1000)) {
        throw "Apache exited ($($process.ExitCode)). See data/error.log."
    }
    Write-Host "Open $url (Apache PID: $($process.Id))"
} else {
    Write-Host "Open $url (Ctrl+C to stop)"
    & $httpd -d $apache -f $config
    if ($LASTEXITCODE -ne 0) { throw "Apache exited ($LASTEXITCODE). See data/error.log." }
}
