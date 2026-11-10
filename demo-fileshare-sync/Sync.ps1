#requires -Version 5.1
[CmdletBinding()]
param([switch]$SkipWait)
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSScriptRoot 'Sync.Core.psm1') -Force
$runtime = Join-Path $PSScriptRoot '.runtime'
$lock = $null
$context = $null
$code = 0
try {
    $null = New-Item -ItemType Directory -Path $runtime -Force
    $config = Read-SyncConfig $PSScriptRoot
    if (Test-PythonSyncMode $config) {
        $python = Get-Command python.exe -ErrorAction Stop
        $syncArgs = @((Join-Path $PSScriptRoot 'web_login_upload.py'), '--once')
        if ($SkipWait) { $syncArgs += '--skip-wait' }
        & $python.Source @syncArgs
        $pythonCode = $LASTEXITCODE
        if ($pythonCode -eq 2) {
            $task = Get-ScheduledTask -TaskName $config.TaskName -ErrorAction SilentlyContinue
            $scriptPath = Join-Path $PSScriptRoot 'Sync.ps1'
            if ($task) {
                $owned = @($task.Actions | Where-Object { $_.Arguments.IndexOf(('"' + $scriptPath + '"'), [StringComparison]::OrdinalIgnoreCase) -ge 0 })
                if ($owned.Count -gt 0) {
                    $null = Disable-ScheduledTask -TaskName $config.TaskName
                    Write-SyncLog $runtime 'AUTH_REQUIRED 已暂停计划任务；请完成 Python 登录或更新凭据，再重新开启自动更新。'
                }
            }
        }
        exit $pythonCode
    }
    try {
        $lock = [IO.File]::Open((Join-Path $runtime 'sync.lock'), [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
    } catch [IO.IOException] {
        Write-Host '已有同步任务运行，本次跳过。'
        exit 0
    }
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
