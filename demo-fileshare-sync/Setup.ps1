#requires -Version 5.1
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSScriptRoot 'Sync.Core.psm1') -Force
$config = Read-SyncConfig $PSScriptRoot
$runtime = Join-Path $PSScriptRoot '.runtime'
$context = $null
try {
    Write-Host '首次配置：请输入网盘的 WebDAV 地址和账号。'
    Write-Host '在网盘“文件设置”中复制 WebDAV 地址，应以 remote.php/dav/files/用户ID/ 结尾。'
    Write-Host '如果该地址包含了子文件夹，请只保留到 用户ID/。'
    Write-Host ('服务器：' + $config.ServerUrl)
    $defaultUrl = [string]$config.WebDavBaseUrl
    $url = Read-Host ('WebDAV 根地址' + $(if ($defaultUrl) { " [回车使用 $defaultUrl]" } else { '' }))
    if ($url) { $config.WebDavBaseUrl = $url.Trim() }
    if (-not $config.WebDavBaseUrl) { throw 'WebDAV 地址不能为空。' }
    $uri = [uri]$config.WebDavBaseUrl
    if ($uri.Authority -ne ([uri]$config.ServerUrl).Authority) { throw 'WebDAV 地址必须属于 config.json 中的网盘服务器。' }
    Write-Host '输入 WebDAV 账号及应用密码（密码不会显示或写入代码）。'
    $credential = Get-Credential -Message '网盘 WebDAV 账号 / 应用密码'
    if (-not $credential) { throw '已取消配置。' }
    $context = New-SyncContext $config $credential
    Assert-RemoteParent $context
    Write-Host ('连接成功，目标：' + $config.RemoteParent + '/' + $config.RemoteFolderName)
    $null = New-Item -ItemType Directory -Path $runtime -Force
    # Credentials and logs are restricted to this Windows account and SYSTEM.
    $acl = [Security.AccessControl.DirectorySecurity]::new()
    $acl.SetAccessRuleProtection($true, $false)
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent().User
    $acl.SetOwner($identity)
    foreach ($sid in @($identity, [Security.Principal.SecurityIdentifier]::new('S-1-5-18'))) {
        $rule = [Security.AccessControl.FileSystemAccessRule]::new($sid, 'FullControl', 'ContainerInherit,ObjectInherit', 'None', 'Allow')
        $acl.AddAccessRule($rule)
    }
    Set-Acl -LiteralPath $runtime -AclObject $acl
    $credential | Export-Clixml -LiteralPath (Join-Path $runtime 'credential.xml') -Force
    $config | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'config.json') -Encoding UTF8
    Write-Host '配置已保存。可回到菜单选择手动更新或自动更新。'
} finally {
    if ($context) { $context.Client.Dispose() }
}
