#requires -Version 5.1
$ErrorActionPreference = 'Stop'
while ($true) {
    Write-Host ''
    Write-Host '===== demo 文件夹同步 ====='
    Write-Host '1. 配置 / 更新网盘账号'
    Write-Host '2. 手动更新（立即同步一次）'
    Write-Host '3. 开启自动更新（默认每分钟）'
    Write-Host '4. 关闭自动更新'
    Write-Host '5. 查看自动更新状态'
    Write-Host '6. 查看最近同步日志'
    Write-Host '7. Python 网页登录 / 上传（CAS 方案）'
    Write-Host '8. 设置本地监控文件夹和云盘目标文件夹'
    Write-Host '9. 管理多组任务 / 首次方式 / 压缩上传 / 静默等待'
    Write-Host '0. 退出菜单'
    $choice = Read-Host '请选择'
    try {
        switch ($choice) {
            '1' { & (Join-Path $PSScriptRoot 'Setup.ps1') }
            '2' {
                & (Join-Path $PSHOME 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'Sync.ps1') -SkipWait
                if ($LASTEXITCODE -ne 0) { Write-Host '本次更新失败，详见日志。' }
            }
            '3' { & (Join-Path $PSScriptRoot 'AutoSync.ps1') -Action Enable }
            '4' { & (Join-Path $PSScriptRoot 'AutoSync.ps1') -Action Disable }
            '5' { & (Join-Path $PSScriptRoot 'AutoSync.ps1') -Action Status }
            '6' {
                $log = Join-Path $PSScriptRoot '.runtime\sync.log'
                if (Test-Path -LiteralPath $log) { Get-Content -LiteralPath $log -Tail 40 -Encoding UTF8 }
                else { Write-Host '暂无日志。' }
            }
            '7' {
                $python = Get-Command python.exe -ErrorAction Stop
                & $python.Source (Join-Path $PSScriptRoot 'web_login_upload.py') --menu
            }
            '8' {
                $python = Get-Command python.exe -ErrorAction Stop
                & $python.Source (Join-Path $PSScriptRoot 'web_login_upload.py') --configure
            }
            '9' {
                $python = Get-Command python.exe -ErrorAction Stop
                & $python.Source (Join-Path $PSScriptRoot 'web_login_upload.py') --manage-jobs
            }
            '0' { return }
            default { Write-Host '请输入 0 到 9。' }
        }
    } catch { Write-Host ('操作失败：' + $_.Exception.Message) -ForegroundColor Red }
}
