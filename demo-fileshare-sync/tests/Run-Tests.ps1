#requires -Version 5.1
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
Import-Module (Join-Path (Split-Path $PSScriptRoot -Parent) 'Sync.Core.psm1') -Force
$work = Join-Path $PSScriptRoot ('.work\' + [guid]::NewGuid().ToString('N'))
$null = New-Item -ItemType Directory -Path $work -Force
$source = Join-Path $work 'source'
$runtime = Join-Path $work 'runtime'
$null = New-Item -ItemType Directory -Path $source, $runtime -Force
$python = (Get-Command python.exe -ErrorAction Stop).Source
$fixture = Join-Path $PSScriptRoot 'dav_fixture.py'
$process = Start-Process -FilePath $python -ArgumentList @('-u', ('"' + $fixture + '"'), '--work', ('"' + $work + '"')) -WindowStyle Hidden -PassThru -RedirectStandardError (Join-Path $work 'server.err') -RedirectStandardOutput (Join-Path $work 'server.out')
$context = $null
$checks = 0
function Assert-True([bool]$Condition, [string]$Message) {
    if (-not $Condition) { throw "ASSERTION FAILED: $Message" }
    $script:checks++
    Write-Host "PASS $Message"
}
function Assert-Throws([scriptblock]$Body, [string]$Pattern, [string]$Message) {
    $caught = $false
    try { & $Body } catch {
        if ($_.Exception.Message -notmatch $Pattern) { throw }
        $caught = $true
    }
    Assert-True $caught $Message
}
function Get-Requests {
    @(Get-Content -LiteralPath (Join-Path $work 'requests.jsonl') -Encoding UTF8 | ForEach-Object { $_ | ConvertFrom-Json })
}
function Run-Pass { Invoke-SyncPass $context $runtime }
try {
    $ready = Join-Path $work 'ready.txt'
    for ($i = 0; $i -lt 100 -and -not (Test-Path -LiteralPath $ready); $i++) { Start-Sleep -Milliseconds 100 }
    if (-not (Test-Path -LiteralPath $ready)) { throw 'Local WebDAV fixture did not start.' }
    $port = (Get-Content -LiteralPath $ready -Raw).Trim()
    $config = [pscustomobject]@{
        SourcePath = $source
        WebDavBaseUrl = "http://127.0.0.1:$port/remote.php/dav/files/test/"
        RemoteParent = '/目标/OGSM'
        RemoteFolderName = 'demo'
        TimeoutSeconds = 10
    }
    $credential = [pscredential]::new('test', (ConvertTo-SecureString 'dummy-test-password' -AsPlainText -Force))
    Assert-Throws { New-SyncContext $config $credential } 'HTTPS' 'Production context rejects HTTP'
    $context = New-SyncContext $config $credential -AllowHttpLoopback
    $parent = Join-Path $work 'remote\目标\OGSM'
    $target = Join-Path $parent 'demo'
    Assert-Throws { Run-Pass } 'RemoteParent' 'Missing remote parent is not auto-created'
    Assert-True (-not (Test-Path -LiteralPath $parent)) 'No writes to missing remote parent'
    $null = New-Item -ItemType Directory -Path $parent -Force
    $nested = Join-Path $source '子目录 #+%'
    $null = New-Item -ItemType Directory -Path (Join-Path $nested 'empty'), (Join-Path $source 'empty') -Force
    $name = '文件 & #+%.txt'
    $file = Join-Path $nested $name
    [IO.File]::WriteAllText($file, 'AAAA', [Text.Encoding]::UTF8)
    [IO.File]::WriteAllBytes((Join-Path $source 'zero.bin'), [byte[]]@())
    $bytes = [byte[]]::new(262144)
    [Random]::new(42).NextBytes($bytes)
    [IO.File]::WriteAllBytes((Join-Path $source 'binary.bin'), $bytes)
    $result = Run-Pass
    Assert-True ($result.Uploaded -eq 3) 'Initial upload sends every file'
    Assert-True (Test-Path -LiteralPath (Join-Path $target 'empty') -PathType Container) 'Empty directory preserved'
    $remoteFile = Join-Path (Join-Path $target '子目录 #+%') $name
    Assert-True ([IO.File]::ReadAllText($remoteFile) -eq 'AAAA') 'Unicode and reserved URL characters round-trip'
    Assert-True ((Get-FileHash -LiteralPath (Join-Path $target 'binary.bin')).Hash -eq (Get-FileHash -LiteralPath (Join-Path $source 'binary.bin')).Hash) 'Binary upload preserves exact bytes'
    Assert-True ((Get-Item -LiteralPath (Join-Path $target 'zero.bin')).Length -eq 0) 'Zero-byte upload supported'
    $puts = @(Get-Requests | Where-Object method -eq 'PUT').Count
    $result = Run-Pass
    Assert-True ($result.Uploaded -eq 0 -and $result.Unchanged -eq 3) 'Second run skips unchanged files'
    Assert-True (@(Get-Requests | Where-Object method -eq 'PUT').Count -eq $puts) 'Skipped files make no PUT requests'
    $time = (Get-Item -LiteralPath $file).LastWriteTimeUtc
    [IO.File]::WriteAllText($file, 'BBBB', [Text.Encoding]::UTF8)
    [IO.File]::SetLastWriteTimeUtc($file, $time)
    $result = Run-Pass
    Assert-True ($result.Uploaded -eq 1 -and [IO.File]::ReadAllText($remoteFile) -eq 'BBBB') 'Same-size content change with unchanged mtime is detected'
    Remove-Item -LiteralPath $remoteFile
    $result = Run-Pass
    Assert-True ($result.Uploaded -eq 1 -and (Test-Path -LiteralPath $remoteFile)) 'Deleted remote file is restored'
    [IO.File]::WriteAllText($remoteFile, 'CCCC', [Text.Encoding]::UTF8)
    $result = Run-Pass
    Assert-True ($result.Uploaded -eq 1 -and [IO.File]::ReadAllText($remoteFile) -eq 'BBBB') 'Source overwrites remote changes'
    Remove-Item -LiteralPath $file
    $result = Run-Pass
    Assert-True (Test-Path -LiteralPath $remoteFile) 'Source deletion does not delete remote data'
    Assert-True (@(Get-Requests | Where-Object method -eq 'DELETE').Count -eq 0) 'No DELETE requests are sent'
    [IO.File]::WriteAllText((Join-Path $source 'fail.bin'), 'retry me')
    [IO.File]::WriteAllText((Join-Path $source 'good.bin'), 'keep going')
    @{ method = 'PUT'; name = 'fail.bin'; status = 403 } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $work 'control.json') -Encoding UTF8
    Assert-Throws { Run-Pass } 'failed; see sync.log' 'Failed upload is reported'
    Assert-True (Test-Path -LiteralPath (Join-Path $target 'good.bin')) 'One failed upload does not block other files'
    $state = Get-Content -LiteralPath (Join-Path $runtime 'state.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    Assert-True ($null -eq $state.Files.PSObject.Properties['fail.bin']) 'Failed upload is not marked successful'
    Remove-Item -LiteralPath (Join-Path $work 'control.json')
    $result = Run-Pass
    Assert-True ($result.Uploaded -eq 1 -and (Test-Path -LiteralPath (Join-Path $target 'fail.bin'))) 'Failed file retries on next run'
    [IO.File]::WriteAllText((Join-Path $source 'transient.bin'), 'retry network')
    @{ method = 'PUT'; name = 'transient.bin'; status = 503 } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $work 'control.json') -Encoding UTF8
    Assert-Throws { Run-Pass } 'failed; see sync.log' 'Transient HTTP failure reports exhaustion'
    $attempts = @(Get-Requests | Where-Object { $_.method -eq 'PUT' -and $_.path.EndsWith('/transient.bin') }).Count
    Assert-True ($attempts -eq 3) 'Transient HTTP failure retries exactly three times'
    Remove-Item -LiteralPath (Join-Path $work 'control.json')
    $null = Run-Pass
    [IO.File]::WriteAllText((Join-Path $source 'conflict.bin'), 'local writer')
    @{ after_put_replace_name = 'conflict.bin' } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $work 'control.json') -Encoding UTF8
    Assert-Throws { Run-Pass } 'failed; see sync.log' 'Concurrent remote rewrite is reported'
    $state = Get-Content -LiteralPath (Join-Path $runtime 'state.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    Assert-True ($null -eq $state.Files.PSObject.Properties['conflict.bin']) 'Concurrent remote rewrite is not marked successful'
    Remove-Item -LiteralPath (Join-Path $work 'control.json')
    $result = Run-Pass
    Assert-True ($result.Uploaded -eq 1 -and [IO.File]::ReadAllText((Join-Path $target 'conflict.bin')) -eq 'local writer') 'Concurrent rewrite is corrected next run'
    $oldSource = $config.SourcePath
    $config.SourcePath = Join-Path $work 'missing-source'
    $count = @(Get-Requests).Count
    Assert-Throws { Run-Pass } 'Source unavailable' 'Unavailable source aborts safely'
    Assert-True (@(Get-Requests).Count -eq $count) 'Unavailable source causes no remote requests'
    $config.SourcePath = $oldSource
    $lockPath = Join-Path $runtime 'lock-test'
    $lock = [IO.File]::Open($lockPath, 'OpenOrCreate', 'ReadWrite', 'None')
    try {
        Assert-Throws { [IO.File]::Open($lockPath, 'OpenOrCreate', 'ReadWrite', 'None') } 'another process|另一个进程' 'Exclusive file lock prevents concurrent runs'
    } finally { $lock.Dispose() }
    $wrong = [pscredential]::new('test', (ConvertTo-SecureString 'wrong' -AsPlainText -Force))
    $other = New-SyncContext $config $wrong -AllowHttpLoopback
    try { Assert-Throws { Assert-RemoteParent $other } 'HTTP 401' 'Invalid credentials fail without upload' }
    finally { $other.Client.Dispose() }
    Write-Host "ALL $checks CHECKS PASSED"
    Write-Host "Test artifacts: $work"
} finally {
    if ($context) { $context.Client.Dispose() }
    if ($process -and -not $process.HasExited) { Stop-Process -Id $process.Id }
}
