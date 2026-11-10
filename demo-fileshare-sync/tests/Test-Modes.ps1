#requires -Version 5.1
# Inspect real ScheduledTasks definitions, but mock registration and removal.
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
# Load the real constructors before defining mocks, so autoload cannot replace them.
Import-Module ScheduledTasks
$root = Split-Path $PSScriptRoot -Parent
$work = Join-Path $PSScriptRoot ('.work\modes-' + [guid]::NewGuid().ToString('N'))
$null = New-Item -ItemType Directory -Path (Join-Path $work '.runtime') -Force
foreach ($name in @('config.json', 'Sync.Core.psm1', 'AutoSync.ps1', 'Menu.ps1', 'Sync.ps1')) {
    $source = Join-Path $root $name
    if ($name -eq 'config.json') { $source = Join-Path $root 'config.example.json' }
    Copy-Item -LiteralPath $source -Destination (Join-Path $work $name)
}
$testConfig = Get-Content -LiteralPath (Join-Path $work 'config.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$testConfig.TaskName = 'DemoSync-Test-' + [guid]::NewGuid().ToString('N')
$testConfig.QuietSeconds = 0
$testConfig | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $work 'config.json') -Encoding UTF8
[IO.File]::WriteAllText((Join-Path $work '.runtime\credential.xml'), 'test placeholder; never imported')
$global:syncModeTest = @{}
$global:syncModeTest.existing = $null
$global:syncModeTest.registered = $null
$global:syncModeTest.started = ''
$global:syncModeTest.removed = ''
$global:syncModeTest.checks = 0
function Assert-True([bool]$Condition, [string]$Message) {
    if (-not $Condition) { throw "ASSERTION FAILED: $Message" }
    $global:syncModeTest.checks++
    Write-Host "PASS $Message"
}
function Get-ScheduledTask { param($TaskName, $ErrorAction); return $global:syncModeTest.existing }
function Register-ScheduledTask {
    param($TaskName, $Action, $Trigger, $Principal, $Settings, $Description, [switch]$Force)
    $global:syncModeTest.registered = @{ Name = $TaskName; Action = $Action; Triggers = $Trigger; Principal = $Principal; Settings = $Settings }
}
function Start-ScheduledTask { param($TaskName); $global:syncModeTest.started = $TaskName }
function Unregister-ScheduledTask { param($TaskName, [switch]$Confirm); $global:syncModeTest.removed = $TaskName }
$scriptPath = Join-Path $work 'AutoSync.ps1'
& $scriptPath -Action Status
Assert-True ($null -eq $global:syncModeTest.registered) 'Status does not enable automatic updates'
& $scriptPath -Action Enable
$task = $global:syncModeTest.registered
Assert-True ($null -ne $task) 'Enable creates a task definition'
Assert-True ($global:syncModeTest.started -eq $task.Name) 'Enable starts first update immediately'
Assert-True ($task.Action.Arguments.Contains('"' + (Join-Path $work 'Sync.ps1') + '"')) 'Task quotes the absolute sync script path'
Assert-True ($task.Action.Arguments.Contains('-NonInteractive') -and $task.Action.Arguments.Contains('-WindowStyle Hidden')) 'Background run is noninteractive and hidden'
Assert-True ($task.Triggers.Count -eq 2) 'Task has timer and logon triggers'
$timer = @($task.Triggers | Where-Object { $_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger' })[0]
Assert-True ($timer.Repetition.Interval -eq 'PT1M' -and -not $timer.Repetition.Duration) 'One-minute repetition has no expiry'
Assert-True ($task.Principal.LogonType -eq 3 -and $task.Principal.RunLevel -eq 0) 'Task uses current interactive user without elevation'
Assert-True ($task.Settings.MultipleInstances -eq 2) 'Task scheduler ignores duplicate instances'
$global:syncModeTest.existing = [pscustomobject]@{ Actions = @([pscustomobject]@{ Arguments = $task.Action.Arguments }) }
& $scriptPath -Action Disable
Assert-True ($global:syncModeTest.removed -eq $task.Name) 'Disable unregisters only the owned task'
$global:syncModeTest.existing = [pscustomobject]@{ Actions = @([pscustomobject]@{ Arguments = '-File "D:\other\script.ps1"' }) }
$caught = $false
try { & $scriptPath -Action Enable } catch { $caught = $true }
Assert-True $caught 'Unrelated task with the same name is preserved'
# Exercise the real menu dispatcher with controlled Read-Host input.
$global:syncModeTest.existing = $null
$global:syncModeTest.answers = [Collections.Generic.Queue[string]]::new()
foreach ($answer in @('5', '3', '4', '6', '0')) { $global:syncModeTest.answers.Enqueue($answer) }
function Read-Host { param($Prompt); return $global:syncModeTest.answers.Dequeue() }
& (Join-Path $work 'Menu.ps1')
Assert-True ($global:syncModeTest.answers.Count -eq 0) 'Menu supports status, enable, disable, logs and exit without terminating early'
$sourceText = [IO.File]::ReadAllText((Join-Path $root 'Menu.ps1'), [Text.Encoding]::UTF8)
Assert-True ($sourceText.Contains("'2' {") -and $sourceText.Contains("'Sync.ps1'")) 'Manual menu entry invokes the same sync script'
# A harmless Python stand-in verifies the real menu passes --configure.
$pythonStandIn = @'
import pathlib
import sys
pathlib.Path(__file__).with_name('configure-called.txt').write_text('|'.join(sys.argv[1:]), encoding='utf-8')
'@
[IO.File]::WriteAllText((Join-Path $work 'web_login_upload.py'), $pythonStandIn, [Text.Encoding]::UTF8)
$global:syncModeTest.registered = $null
foreach ($answer in @('8', '0')) { $global:syncModeTest.answers.Enqueue($answer) }
& (Join-Path $work 'Menu.ps1')
Assert-True ((Get-Content -LiteralPath (Join-Path $work 'configure-called.txt') -Raw -Encoding UTF8) -eq '--configure') 'Folder settings menu invokes Python configure mode'
Assert-True ($null -eq $global:syncModeTest.registered) 'Folder settings menu does not enable automatic updates'
foreach ($answer in @('9', '0')) { $global:syncModeTest.answers.Enqueue($answer) }
& (Join-Path $work 'Menu.ps1')
Assert-True ((Get-Content -LiteralPath (Join-Path $work 'configure-called.txt') -Raw -Encoding UTF8) -eq '--manage-jobs') 'Multi-task menu invokes Python task manager'
$bootstrap = Join-Path $work 'bootstrap'
$null = New-Item -ItemType Directory -Path $bootstrap
Copy-Item -LiteralPath (Join-Path $root 'config.example.json') -Destination (Join-Path $bootstrap 'config.example.json')
Import-Module (Join-Path $root 'Sync.Core.psm1') -Force
$bootstrapConfig = Read-SyncConfig $bootstrap
Assert-True (Test-Path -LiteralPath (Join-Path $bootstrap 'config.json')) 'PowerShell creates missing local config from template'
Assert-True (-not $bootstrapConfig.AutoLogin -and $bootstrapConfig.Password -eq '') 'Template contains no saved password and defaults to manual authentication'
$bootstrapConfig.QuietSeconds = 0
Assert-True (-not (Test-PythonSyncMode $bootstrapConfig)) 'Legacy single-folder config keeps its original backend'
$bootstrapConfig.QuietSeconds = 300
Assert-True (Test-PythonSyncMode $bootstrapConfig) 'Quiet-period mode selects Python backend'
$bootstrapConfig.QuietSeconds = 0
$bootstrapConfig.UploadAsZip = $true
Assert-True (Test-PythonSyncMode $bootstrapConfig) 'Whole-directory ZIP mode selects Python backend'
$multiConfig = Get-Content -LiteralPath (Join-Path $work 'config.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$multiConfig.SyncJobs = @([pscustomobject]@{ SourcePath = $work; RemotePath = '/test/one'; InitialSync = 'skip_existing' })
$multiConfig | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $work 'config.json') -Encoding UTF8
Assert-True (Test-PythonSyncMode $multiConfig) 'Multi-folder config selects Python backend'
& (Join-Path $PSHOME 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File (Join-Path $work 'Sync.ps1')
Assert-True ($LASTEXITCODE -eq 0 -and (Get-Content -LiteralPath (Join-Path $work 'configure-called.txt') -Raw -Encoding UTF8) -eq '--once') 'Scheduled sync wrapper dispatches Python without taking its file lock'
& (Join-Path $PSHOME 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File (Join-Path $work 'Sync.ps1') -SkipWait
Assert-True ($LASTEXITCODE -eq 0 -and (Get-Content -LiteralPath (Join-Path $work 'configure-called.txt') -Raw -Encoding UTF8) -eq '--once|--skip-wait') 'Manual sync wrapper skips waiting for this pass'
foreach ($answer in @('2', '0')) { $global:syncModeTest.answers.Enqueue($answer) }
& (Join-Path $work 'Menu.ps1')
Assert-True ((Get-Content -LiteralPath (Join-Path $work 'configure-called.txt') -Raw -Encoding UTF8) -eq '--once|--skip-wait') 'Manual menu entry requests immediate Python sync'
$global:syncModeTest.existing = $null
[IO.File]::WriteAllText((Join-Path $work '.runtime\web-session.bin'), 'test placeholder; not decrypted')
& $scriptPath -Action Enable
Assert-True ($global:syncModeTest.started -eq $multiConfig.TaskName) 'Multi-folder scheduled task can use a saved Python session'
$authWrapper = @'
Import-Module ScheduledTasks
function Get-ScheduledTask {
    param($TaskName, $ErrorAction)
    return [pscustomobject]@{ Actions = @([pscustomobject]@{ Arguments = '-File "' + (Join-Path $PSScriptRoot 'Sync.ps1') + '"' }) }
}
function Disable-ScheduledTask {
    param($TaskName)
    [IO.File]::WriteAllText((Join-Path $PSScriptRoot 'paused.txt'), $TaskName)
}
& (Join-Path $PSScriptRoot 'Sync.ps1')
exit $LASTEXITCODE
'@
[IO.File]::WriteAllText((Join-Path $work 'Auth-Pause-Test.ps1'), $authWrapper, [Text.Encoding]::UTF8)
[IO.File]::WriteAllText((Join-Path $work 'web_login_upload.py'), ($pythonStandIn + "`n" + 'sys.exit(2)'), [Text.Encoding]::UTF8)
& (Join-Path $PSHOME 'powershell.exe') -NoProfile -ExecutionPolicy Bypass -File (Join-Path $work 'Auth-Pause-Test.ps1')
Assert-True ($LASTEXITCODE -eq 2 -and (Get-Content -LiteralPath (Join-Path $work 'paused.txt') -Raw) -eq $multiConfig.TaskName) 'Authentication failure pauses only the owned scheduled task (mocked)'
Write-Host "ALL $($global:syncModeTest.checks) MODE CHECKS PASSED (no task was registered)"
