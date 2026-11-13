param([switch]$Uninstall, [switch]$BuildOnly)
$ErrorActionPreference = 'Stop'
$hostName = 'net.tplinkmodem.auto_continue'
$registryPaths = @(
    "HKCU:\Software\Microsoft\Edge\NativeMessagingHosts\$hostName",
    "HKCU:\Software\Google\Chrome\NativeMessagingHosts\$hostName"
)
if ($Uninstall) {
    foreach ($registryPath in $registryPaths) {
        if (Test-Path -LiteralPath $registryPath) { Remove-Item -LiteralPath $registryPath }
    }
    Write-Host 'Native helper registration removed. No system certificate was changed.'
    exit 0
}

$framework = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319'
if (!(Test-Path -LiteralPath (Join-Path $framework 'csc.exe'))) {
    $framework = Join-Path $env:WINDIR 'Microsoft.NET\Framework\v4.0.30319'
}
$compiler = Join-Path $framework 'csc.exe'
$wpf = Join-Path $framework 'WPF'
$exePath = Join-Path $PSScriptRoot 'TplinkCertificateHelper.exe'
$sourcePath = Join-Path $PSScriptRoot 'NativeHost.cs'
$refs = @(
    (Join-Path $wpf 'UIAutomationClient.dll'),
    (Join-Path $wpf 'UIAutomationTypes.dll'),
    (Join-Path $wpf 'WindowsBase.dll'),
    (Join-Path $framework 'System.Web.Extensions.dll')
)
$compilerArgs = @('/nologo', '/target:exe', '/optimize+', '/codepage:65001', "/out:$exePath")
foreach ($reference in $refs) { $compilerArgs += "/reference:$reference" }
& $compiler @compilerArgs $sourcePath
if ($LASTEXITCODE -ne 0) { throw 'Native helper compilation failed.' }
if ($BuildOnly) { Write-Host "Built: $exePath"; exit 0 }

$manifestPath = Join-Path (Split-Path $PSScriptRoot -Parent) 'manifest.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
$hash = [System.Security.Cryptography.SHA256]::Create()
try { $digest = $hash.ComputeHash([Convert]::FromBase64String($manifest.key)) } finally { $hash.Dispose() }
$extensionId = -join ($digest[0..15] | ForEach-Object {
    [string][char](97 + ($_ -shr 4)) + [string][char](97 + ($_ -band 15))
})
$hostManifestPath = Join-Path $PSScriptRoot "$hostName.json"
$hostManifest = [ordered]@{
    name = $hostName
    description = 'TP-Link router certificate page helper'
    path = $exePath
    type = 'stdio'
    allowed_origins = @("chrome-extension://$extensionId/")
}
$utf8 = New-Object System.Text.UTF8Encoding($false)
[IO.File]::WriteAllText($hostManifestPath, ($hostManifest | ConvertTo-Json -Depth 5), $utf8)
foreach ($registryPath in $registryPaths) {
    New-Item -Path $registryPath -Force | Out-Null
    Set-Item -LiteralPath $registryPath -Value $hostManifestPath
}
Write-Host "Installed for Edge and Chrome, current user only. Extension ID: $extensionId"
Write-Host 'Keep this folder in its current location. Re-run install.cmd after moving it.'
