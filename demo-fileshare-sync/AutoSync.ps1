#requires -Version 5.1
[CmdletBinding()]
param([ValidateSet('Enable', 'Disable', 'Status')][string]$Action = 'Status')
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSScriptRoot 'Sync.Core.psm1') -Force
$config = Read-SyncConfig $PSScriptRoot
$taskName = [string]$config.TaskName
$task = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
if ($Action -eq 'Status') {
    if (-not $task) { Write-Host '自动更新：未开启'; return }
    $task | Select-Object TaskName, State | Format-List
    Get-ScheduledTaskInfo -TaskName $taskName | Select-Object LastRunTime, LastTaskResult, NextRunTime | Format-List
    Write-Host 'LastTaskResult 为 0 表示成功；1 表示同步失败；2 表示需要重新认证，Python 模式下会暂停本工具的计划任务。'
    return
}
$scriptPath = Join-Path $PSScriptRoot 'Sync.ps1'
if ($task) {
    # Do not replace, stop or unregister an unrelated task with the same name.
    $owned = @($task.Actions | Where-Object { $_.Arguments.IndexOf(('"' + $scriptPath + '"'), [StringComparison]::OrdinalIgnoreCase) -ge 0 })
    if ($owned.Count -eq 0) { throw '同名任务属于其他程序，请修改 config.json 的 TaskName。' }
}
if ($Action -eq 'Disable') {
    if ($task) { Unregister-ScheduledTask -TaskName $taskName -Confirm:$false }
    Write-Host '自动更新已关闭；正在执行的本轮上传会完成，仍可手动更新。'
    return
}
if (Test-PythonSyncMode $config) {
    $null = Get-Command python.exe -ErrorAction Stop
    $hasSession = Test-Path -LiteralPath (Join-Path $PSScriptRoot '.runtime\web-session.bin')
    $auto = $config.PSObject.Properties['AutoLogin']
    $username = $config.PSObject.Properties['Username']
    $password = $config.PSObject.Properties['Password']
    $hasLogin = $auto -and $auto.Value -eq $true -and $username -and $username.Value -and $password -and $password.Value
    if (-not $hasSession -and -not $hasLogin) { throw '请先在 Python 菜单登录，或保存自动登录账号密码。' }
} elseif (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot '.runtime\credential.xml'))) { throw '请先配置账号。' }
$exe = Join-Path $PSHOME 'powershell.exe'
$arguments = '-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File "' + $scriptPath + '"'
$taskAction = New-ScheduledTaskAction -Execute $exe -Argument $arguments -WorkingDirectory $PSScriptRoot
$interval = New-TimeSpan -Minutes ([int]$config.IntervalMinutes)
$timer = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval $interval
$logon = New-ScheduledTaskTrigger -AtLogOn -User ([Security.Principal.WindowsIdentity]::GetCurrent().Name)
$principal = New-ScheduledTaskPrincipal -UserId ([Security.Principal.WindowsIdentity]::GetCurrent().Name) -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 12)
$null = Register-ScheduledTask -TaskName $taskName -Action $taskAction -Trigger @($timer, $logon) -Principal $principal -Settings $settings -Description '按配置单向更新本地文件夹到公司网盘，不传播删除。' -Force
Start-ScheduledTask -TaskName $taskName
Write-Host ('自动更新已开启，每 {0} 分钟检查一次，并已启动首次同步。' -f $config.IntervalMinutes)
Write-Host '当前 Windows 用户登录、电脑开机且两端可访问时运行。无需保持菜单窗口打开。'
