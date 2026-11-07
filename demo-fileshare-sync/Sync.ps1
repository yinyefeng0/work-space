#requires -Version 5.1
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSScriptRoot 'Sync.Core.psm1') -Force
$runtime = Join-Path $PSScriptRoot '.runtime'
$lock = $null
$context = $null
$code = 0
try {
    $null = New-Item -ItemType Directory -Path $runtime -Force
    try {
        $lock = [IO.File]::Open((Join-Path $runtime 'sync.lock'), [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
    } catch [IO.IOException] {
        Write-Host '已有同步任务运行，本次跳过。'
        exit 0
    }
    $config = Read-SyncConfig $PSScriptRoot
    $credentialPath = Join-Path $runtime 'credential.xml'
    if (-not (Test-Path -LiteralPath $credentialPath)) { throw '请先运行 Menu.ps1 中的“配置账号”。' }
    $credential = Import-Clixml -LiteralPath $credentialPath
    $context = New-SyncContext $config $credential
    $null = Invoke-SyncPass $context $runtime
} catch {
    Write-SyncLog $runtime "FAILED $($_.Exception.Message)"
    $code = 1
} finally {
    if ($context) { $context.Client.Dispose() }
    if ($lock) { $lock.Dispose() }
}
exit $code
