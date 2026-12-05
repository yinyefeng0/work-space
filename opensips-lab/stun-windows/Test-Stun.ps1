[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [string] $Server,

    [ValidateRange(1, 65535)]
    [int] $Port = 3479
)

$ErrorActionPreference = 'Stop'

function Read-NetworkUInt16([byte[]] $Bytes, [int] $Offset) {
    return (([int] $Bytes[$Offset] -shl 8) -bor [int] $Bytes[$Offset + 1])
}

$cookie = [byte[]] (0x21, 0x12, 0xA4, 0x42)
$transaction = New-Object byte[] 12
$random = [System.Security.Cryptography.RandomNumberGenerator]::Create()
try {
    $random.GetBytes($transaction)
} finally {
    $random.Dispose()
}

$request = [byte[]] (0x00, 0x01, 0x00, 0x00) + $cookie + $transaction
$udp = [System.Net.Sockets.UdpClient]::new([System.Net.Sockets.AddressFamily]::InterNetwork)
try {
    $udp.Client.ReceiveTimeout = 3000
    $udp.Connect($Server, $Port)
    $local = $udp.Client.LocalEndPoint
    [void] $udp.Send($request, $request.Length)
    $peer = [System.Net.IPEndPoint]::new([System.Net.IPAddress]::Any, 0)
    $response = $udp.Receive([ref] $peer)
} finally {
    $udp.Dispose()
}

if ($response.Length -lt 20 -or (Read-NetworkUInt16 $response 0) -ne 0x0101) {
    throw 'The endpoint did not return a STUN Binding Success response.'
}
if ([BitConverter]::ToString($response, 4, 16) -ne [BitConverter]::ToString($request, 4, 16)) {
    throw 'The STUN magic cookie or transaction ID does not match the request.'
}
$messageLength = Read-NetworkUInt16 $response 2
if (20 + $messageLength -ne $response.Length -or ($messageLength % 4) -ne 0) {
    throw 'Invalid STUN message length.'
}

$mappedEndpoint = $null
for ($offset = 20; $offset -lt $response.Length;) {
    $type = Read-NetworkUInt16 $response $offset
    $length = Read-NetworkUInt16 $response ($offset + 2)
    $dataOffset = $offset + 4
    $offset = $dataOffset + (($length + 3) -band -4)
    if ($offset -gt $response.Length) { throw 'Truncated STUN attribute.' }
    if ($type -notin (0x20, 0x01) -or $length -ne 8 -or $response[$dataOffset + 1] -ne 0x01) {
        continue
    }

    $mappedPort = Read-NetworkUInt16 $response ($dataOffset + 2)
    $address = New-Object byte[] 4
    [Array]::Copy($response, ($dataOffset + 4), $address, 0, $address.Length)
    if ($type -eq 0x20) {
        $mappedPort = $mappedPort -bxor 0x2112
        for ($i = 0; $i -lt $address.Length; $i++) {
            $address[$i] = $address[$i] -bxor $cookie[$i]
        }
    }
    $mappedEndpoint = [System.Net.IPEndPoint]::new([System.Net.IPAddress]::new($address), $mappedPort)
    if ($type -eq 0x20) { break }
}
if ($null -eq $mappedEndpoint) {
    throw 'The server did not return an IPv4 mapped address.'
}

[pscustomobject] @{
    Result = 'Binding Success'
    Server = $peer.ToString()
    LocalEndpoint = $local.ToString()
    MappedEndpoint = $mappedEndpoint.ToString()
}
