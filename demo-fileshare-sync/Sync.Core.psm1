Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Net.Http

function Read-SyncConfig {
    param([string]$Root)
    $configPath = Join-Path $Root 'config.json'
    if (-not (Test-Path -LiteralPath $configPath)) {
        Copy-Item -LiteralPath (Join-Path $Root 'config.example.json') -Destination $configPath
    }
    $config = Get-Content -LiteralPath $configPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $jobsProperty = $config.PSObject.Properties['SyncJobs']
    if (-not $jobsProperty -or $null -eq $jobsProperty.Value) {
        if ([string]::IsNullOrWhiteSpace($config.SourcePath)) { throw 'SourcePath is required.' }
        if ($config.RemoteFolderName -match '[\\/]' -or $config.RemoteFolderName -in @('', '.', '..')) {
            throw 'RemoteFolderName must be a single folder name.'
        }
    }
    if ([int]$config.IntervalMinutes -lt 1) { throw 'IntervalMinutes must be at least 1.' }
    if ([int]$config.TimeoutSeconds -lt 1) { throw 'TimeoutSeconds must be positive.' }
    return $config
}

function Test-PythonSyncMode {
    param($Config)
    $jobs = $Config.PSObject.Properties['SyncJobs']
    $mode = $Config.PSObject.Properties['InitialSync']
    $zip = $Config.PSObject.Properties['UploadAsZip']
    $quiet = $Config.PSObject.Properties['QuietSeconds']
    return (($jobs -and $null -ne $jobs.Value) -or ($mode -and $mode.Value -eq 'skip_existing') -or
        ($zip -and $zip.Value -eq $true) -or (-not $quiet) -or ([int]$quiet.Value -gt 0))
}

function Write-SyncLog {
    param([string]$Runtime, [string]$Message)
    $path = Join-Path $Runtime 'sync.log'
    if ((Test-Path -LiteralPath $path) -and (Get-Item -LiteralPath $path).Length -gt 5MB) {
        Move-Item -LiteralPath $path -Destination (Join-Path $Runtime 'sync.previous.log') -Force
    }
    $line = '{0} {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Message
    Add-Content -LiteralPath $path -Value $line -Encoding UTF8
    Write-Host $line
}

function New-SyncContext {
    param($Config, [pscredential]$Credential, [switch]$AllowHttpLoopback)
    $base = [uri]$Config.WebDavBaseUrl
    if (-not $base.IsAbsoluteUri -or $base.UserInfo -or $base.Query -or $base.Fragment) {
        throw 'WebDavBaseUrl must be an absolute URL without credentials, query or fragment.'
    }
    if ($base.Scheme -ne 'https' -and -not ($AllowHttpLoopback -and $base.IsLoopback -and $base.Scheme -eq 'http')) {
        throw 'HTTPS is required.'
    }
    if ($base.AbsolutePath -notmatch '/remote\.php/(dav/files/[^/]+|webdav)/?$') {
        throw 'Use the WebDAV root shown in the file settings, not the browser page URL.'
    }
    $handler = [System.Net.Http.HttpClientHandler]::new()
    $handler.AllowAutoRedirect = $false
    $client = [System.Net.Http.HttpClient]::new($handler)
    $client.Timeout = [TimeSpan]::FromSeconds([int]$Config.TimeoutSeconds)
    $password = $Credential.GetNetworkCredential().Password
    $token = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($Credential.UserName + ':' + $password))
    $client.DefaultRequestHeaders.Authorization = [System.Net.Http.Headers.AuthenticationHeaderValue]::new('Basic', $token)
    $password = $null
    $token = $null
    # Keep TLS certificate verification enabled; do not follow authentication redirects.
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    return @{ Config = $Config; Client = $client; Base = $base.AbsoluteUri.TrimEnd('/') }
}

function Get-DavUrl {
    param($Context, [string]$Path)
    $parts = @($Path.Trim('/') -split '/' | Where-Object { $_ -ne '' })
    foreach ($part in $parts) {
        if ($part -in @('.', '..') -or $part.Contains('\')) { throw 'Invalid remote path component.' }
    }
    $encoded = ($parts | ForEach-Object { [uri]::EscapeDataString($_) }) -join '/'
    return $Context.Base + '/' + $encoded
}

function Invoke-DavRequest {
    param($Context, [string]$Method, [string]$Path, [hashtable]$Headers = @{},
          [string]$FilePath, [string]$XmlBody, [int[]]$AllowedStatus = @())
    $url = Get-DavUrl $Context $Path
    for ($attempt = 1; $attempt -le 3; $attempt++) {
        $request = $null
        $response = $null
        $stream = $null
        try {
            $request = [System.Net.Http.HttpRequestMessage]::new([System.Net.Http.HttpMethod]::new($Method), $url)
            foreach ($key in $Headers.Keys) { [void]$request.Headers.TryAddWithoutValidation($key, [string]$Headers[$key]) }
            if ($FilePath) {
                # FileShare.Read denies concurrent writers while this upload reads the file.
                $stream = [IO.File]::Open($FilePath, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::Read)
                $request.Content = [System.Net.Http.StreamContent]::new($stream)
                $request.Content.Headers.ContentLength = $stream.Length
                $request.Content.Headers.ContentType = [System.Net.Http.Headers.MediaTypeHeaderValue]::new('application/octet-stream')
            } elseif ($XmlBody) {
                $request.Content = [System.Net.Http.StringContent]::new($XmlBody, [Text.Encoding]::UTF8, 'application/xml')
            }
            $response = $Context.Client.SendAsync($request).GetAwaiter().GetResult()
            $status = [int]$response.StatusCode
            if (($status -in @(408, 423, 429) -or $status -ge 500) -and $attempt -lt 3) {
                Start-Sleep -Seconds ($attempt * 2)
                continue
            }
            if (-not $response.IsSuccessStatusCode -and $status -notin $AllowedStatus) {
                # Response bodies may contain server internals: never log them or authentication headers.
                throw "WebDAV $Method failed: HTTP $status ($Path). Check account, WebDAV address and folder permissions."
            }
            $etag = ''
            if ($response.Headers.ETag) { $etag = $response.Headers.ETag.ToString() }
            return @{ Status = $status; Body = $response.Content.ReadAsStringAsync().GetAwaiter().GetResult(); ETag = $etag }
        } catch [System.Net.Http.HttpRequestException] {
            if ($attempt -eq 3) { throw "WebDAV network request failed after 3 attempts ($Method $Path)." }
            Start-Sleep -Seconds ($attempt * 2)
        } catch [System.Threading.Tasks.TaskCanceledException] {
            if ($attempt -eq 3) { throw "WebDAV request timed out after 3 attempts ($Method $Path)." }
            Start-Sleep -Seconds ($attempt * 2)
        } finally {
            if ($response) { $response.Dispose() }
            if ($request) { $request.Dispose() }
            if ($stream) { $stream.Dispose() }
        }
    }
}

function Get-DavItem {
    param($Context, [string]$Path)
    $body = '<?xml version="1.0"?><d:propfind xmlns:d="DAV:"><d:prop><d:resourcetype/><d:getetag/><d:getcontentlength/></d:prop></d:propfind>'
    $result = Invoke-DavRequest $Context 'PROPFIND' $Path -Headers @{ Depth = '0' } -XmlBody $body -AllowedStatus @(404)
    if ($result.Status -eq 404) { return $null }
    if ($result.Status -ne 207) { throw "Expected WebDAV multistatus for $Path; got HTTP $($result.Status)." }
    $xml = [System.Xml.XmlDocument]::new()
    $xml.XmlResolver = $null
    $xml.LoadXml($result.Body)
    $ns = [System.Xml.XmlNamespaceManager]::new($xml.NameTable)
    $ns.AddNamespace('d', 'DAV:')
    $prop = $xml.SelectSingleNode('/d:multistatus/d:response/d:propstat[contains(d:status," 200 ")]/d:prop', $ns)
    if (-not $prop) { throw "WebDAV returned no readable properties for $Path." }
    $etag = $prop.SelectSingleNode('d:getetag', $ns)
    $size = $prop.SelectSingleNode('d:getcontentlength', $ns)
    return @{
        IsDirectory = ($null -ne $prop.SelectSingleNode('d:resourcetype/d:collection', $ns))
        ETag = $(if ($etag) { $etag.InnerText } else { '' })
        Length = $(if ($size) { [long]$size.InnerText } else { -1L })
    }
}

function Assert-RemoteParent {
    param($Context)
    $parent = Get-DavItem $Context $Context.Config.RemoteParent
    if (-not $parent -or -not $parent.IsDirectory) {
        throw 'RemoteParent does not exist or is not a directory. Check config.json; no parent directories were created.'
    }
}

function Ensure-DavDirectory {
    param($Context, [string]$Path)
    $item = Get-DavItem $Context $Path
    if (-not $item) {
        $null = Invoke-DavRequest $Context 'MKCOL' $Path -AllowedStatus @(405)
        $item = Get-DavItem $Context $Path
    }
    if (-not $item -or -not $item.IsDirectory) { throw "Remote path is not a directory: $Path" }
}

function Save-SyncState {
    param([string]$Path, [hashtable]$State)
    $temp = $Path + '.tmp'
    $State | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $temp -Encoding UTF8
    if (Test-Path -LiteralPath $Path) { [IO.File]::Replace($temp, $Path, ($Path + '.bak')) }
    else { [IO.File]::Move($temp, $Path) }
}

function Get-SourceEntries {
    param([string]$Root)
    # Enumerate completely before any remote writes. Never follow junctions/symlinks.
    $queue = [Collections.Generic.Queue[string]]::new()
    $queue.Enqueue($Root)
    while ($queue.Count -gt 0) {
        $current = $queue.Dequeue()
        foreach ($item in Get-ChildItem -LiteralPath $current -Force -ErrorAction Stop) {
            if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                throw "Source contains a junction/symlink; exclude or remove it before syncing: $($item.FullName)"
            }
            $item
            if ($item.PSIsContainer) { $queue.Enqueue($item.FullName) }
        }
    }
}

function Invoke-SyncPass {
    param($Context, [string]$Runtime)
    $config = $Context.Config
    $source = [IO.Path]::GetFullPath($config.SourcePath).TrimEnd('\')
    if (-not (Test-Path -LiteralPath $source -PathType Container)) { throw "Source unavailable: $source" }
    $entries = @(Get-SourceEntries $source)
    $statePath = Join-Path $Runtime 'state.json'
    $state = @{ Scope = ''; Files = @{} }
    if (Test-Path -LiteralPath $statePath) {
        $saved = Get-Content -LiteralPath $statePath -Raw -Encoding UTF8 | ConvertFrom-Json
        $state.Scope = [string]$saved.Scope
        foreach ($property in $saved.Files.PSObject.Properties) { $state.Files[$property.Name] = $property.Value }
    }
    $target = $config.RemoteParent.TrimEnd('/') + '/' + $config.RemoteFolderName
    $scope = $source + '|' + $Context.Base + '|' + $target
    if ($state.Scope -cne $scope) { $state = @{ Scope = $scope; Files = @{} } }
    Assert-RemoteParent $Context
    Ensure-DavDirectory $Context $target
    $uploaded = 0
    $skipped = 0
    $failed = 0
    foreach ($entry in $entries) {
        $relative = $entry.FullName.Substring($source.Length + 1).Replace('\', '/')
        $remotePath = $target + '/' + $relative
        try {
            if ($entry.PSIsContainer) { Ensure-DavDirectory $Context $remotePath; continue }
            $before = Get-Item -LiteralPath $entry.FullName -Force
            $hash = (Get-FileHash -LiteralPath $entry.FullName -Algorithm SHA256).Hash
            $after = Get-Item -LiteralPath $entry.FullName -Force
            if ($before.Length -ne $after.Length -or $before.LastWriteTimeUtc -ne $after.LastWriteTimeUtc) {
                throw 'Source changed while hashing; retry next run.'
            }
            $remote = Get-DavItem $Context $remotePath
            if ($remote -and $remote.IsDirectory) { throw 'Destination is a directory with the same name.' }
            $previous = $state.Files[$relative]
            if ($previous -and $previous.Hash -eq $hash -and $remote -and
                $remote.Length -eq $after.Length -and $previous.ETag -and $previous.ETag -ceq $remote.ETag) {
                $skipped++
                continue
            }
            $headers = @{ 'X-OC-Mtime' = [string][long]([DateTimeOffset]$after.LastWriteTimeUtc).ToUnixTimeSeconds() }
            if ($remote -and $remote.ETag) { $headers['If-Match'] = $remote.ETag }
            elseif (-not $remote) { $headers['If-None-Match'] = '*' }
            $putResult = Invoke-DavRequest $Context 'PUT' $remotePath -Headers $headers -FilePath $entry.FullName
            $final = Get-Item -LiteralPath $entry.FullName -Force
            $finalHash = (Get-FileHash -LiteralPath $entry.FullName -Algorithm SHA256).Hash
            if ($final.Length -ne $after.Length -or $final.LastWriteTimeUtc -ne $after.LastWriteTimeUtc -or $finalHash -ne $hash) {
                throw 'Source changed during upload; retry next run.'
            }
            $verified = Get-DavItem $Context $remotePath
            if (-not $verified -or $verified.IsDirectory -or $verified.Length -ne $after.Length) {
                throw 'Uploaded size could not be verified; retry next run.'
            }
            if ($putResult.ETag -and $verified.ETag -and $putResult.ETag -cne $verified.ETag) {
                throw 'Remote file changed immediately after upload; retry next run.'
            }
            $state.Files[$relative] = @{ Hash = $hash; ETag = $verified.ETag }
            Save-SyncState $statePath $state
            $uploaded++
            Write-SyncLog $Runtime "UPLOADED $relative ($($after.Length) bytes)"
        } catch {
            $failed++
            Write-SyncLog $Runtime "ERROR $relative : $($_.Exception.Message)"
        }
    }
    Save-SyncState $statePath $state
    Write-SyncLog $Runtime "DONE uploaded=$uploaded unchanged=$skipped failed=$failed"
    if ($failed -gt 0) { throw "$failed item(s) failed; see sync.log. They will be retried next run." }
    return @{ Uploaded = $uploaded; Unchanged = $skipped; Failed = $failed }
}

Export-ModuleMember -Function Read-SyncConfig, Test-PythonSyncMode, Write-SyncLog, New-SyncContext, Get-DavUrl, Invoke-DavRequest, Get-DavItem, Assert-RemoteParent, Invoke-SyncPass
