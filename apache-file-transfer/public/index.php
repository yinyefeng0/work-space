<?php
declare(strict_types=1);

header('Content-Type: text/html; charset=UTF-8');
header('X-Content-Type-Options: nosniff');
$storageRoot = realpath(getenv('FILE_TRANSFER_STORAGE') ?: '/var/lib/file-transfer/files');
$maxSize = 300 * 1024 * 1024; // 300 MiB
$message = '';
$success = false;

if ($storageRoot === false || !is_dir($storageRoot)) {
    http_response_code(500);
    exit('存储目录不存在或不可读。');
}

function resolveInsideRoot(string $root, string $relative): ?string
{
    $candidate = $relative === ''
        ? $root
        : $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $relative);
    $real = realpath($candidate);
    $prefix = rtrim($root, DIRECTORY_SEPARATOR) . DIRECTORY_SEPARATOR;

    if ($real === false || ($real !== $root && strpos($real, $prefix) !== 0)) {
        return null;
    }

    return $real;
}

function directoryUrl(string $relative): string
{
    return '?dir=' . rawurlencode($relative);
}

function h(string $value): string
{
    return htmlspecialchars($value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function formatSize(int $bytes): string
{
    $units = ['B', 'KiB', 'MiB', 'GiB', 'TiB'];
    $unit = 0;
    $size = (float)$bytes;
    while ($size >= 1024 && $unit < count($units) - 1) {
        $size /= 1024;
        $unit++;
    }
    return ($unit === 0 ? (string)$bytes : number_format($size, 1)) . ' ' . $units[$unit];
}

function icon(string $name): string
{
    $paths = [
        'folder' => '<path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v10H3Z"/>',
        'file' => '<path d="M14 3H5v18h14V8Z"/><path d="M14 3v5h5M8 13h8M8 17h5"/>',
        'upload' => '<path d="M12 16V3m-5 5 5-5 5 5M4 15v6h16v-6"/>',
        'download' => '<path d="M12 3v13m-5-5 5 5 5-5M4 16v5h16v-5"/>',
        'search' => '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
        'arrow' => '<path d="m9 5 7 7-7 7"/>',
        'back' => '<path d="M20 12H4m6-6-6 6 6 6"/>',
        'shield' => '<path d="m12 3 8 3v6c0 5-8 9-8 9s-8-4-8-9V6Z"/><path d="m8 12 3 3 5-6"/>',
        'grid' => '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
        'refresh' => '<path d="M20 7v5h-5M4 17v-5h5"/><path d="M5 8a8 8 0 0 1 14-3l1 2M4 17l1 2a8 8 0 0 0 14-3"/>',
    ];
    return '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' . $paths[$name] . '</svg>';
}

$relativeDir = $_SERVER['REQUEST_METHOD'] === 'POST'
    ? ($_POST['dir'] ?? $_GET['dir'] ?? '')
    : ($_GET['dir'] ?? '');

if (!is_string($relativeDir)) {
    http_response_code(400);
    exit('无效的目录路径。');
}

if (
    str_starts_with($relativeDir, '/') ||
    strpos($relativeDir, '\\') !== false ||
    preg_match('/[\x00-\x1F\x7F]/', $relativeDir)
) {
    http_response_code(400);
    exit('无效的目录路径。');
}

$parts = $relativeDir === '' ? [] : explode('/', $relativeDir);
foreach ($parts as $part) {
    if ($part === '' || $part === '.' || $part === '..') {
        http_response_code(400);
        exit('无效的目录路径。');
    }
}

$currentPath = resolveInsideRoot($storageRoot, $relativeDir);
if ($currentPath === null || !is_dir($currentPath)) {
    http_response_code(404);
    exit('目录不存在。');
}

if (isset($_GET['download'])) {
    $name = $_GET['download'];
    if (
        !is_string($name) ||
        $name === '' ||
        basename($name) !== $name ||
        preg_match('/[\x00-\x1F\x7F]/', $name) ||
        strpos($name, '\\') !== false
    ) {
        http_response_code(400);
        exit('无效的文件名。');
    }

    $downloadRelative = $relativeDir === '' ? $name : $relativeDir . '/' . $name;
    $path = resolveInsideRoot($storageRoot, $downloadRelative);
    if ($path === null || !is_file($path)) {
        http_response_code(404);
        exit('文件不存在。');
    }

    header('Content-Type: application/octet-stream');
    header("Content-Disposition: attachment; filename*=UTF-8''" . rawurlencode($name));
    header('Content-Length: ' . (string)filesize($path));
    readfile($path);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $file = $_FILES['file'] ?? null;

    if (!is_array($file) || !isset($file['error'], $file['name'], $file['size'], $file['tmp_name']) ||
        !is_int($file['error']) || !is_string($file['name']) || !is_int($file['size']) || !is_string($file['tmp_name'])) {
        $message = '上传失败。请检查 PHP 的 post_max_size 和 upload_max_filesize 设置。';
    } elseif ($file['error'] !== UPLOAD_ERR_OK) {
        switch ($file['error']) {
            case UPLOAD_ERR_INI_SIZE:
            case UPLOAD_ERR_FORM_SIZE:
                $message = '文件超过服务器允许的大小。';
                break;
            case UPLOAD_ERR_PARTIAL:
                $message = '文件只上传了一部分，请重试。';
                break;
            case UPLOAD_ERR_NO_FILE:
                $message = '请选择要上传的文件。';
                break;
            default:
                $message = '上传失败，错误代码：' . (int)$file['error'];
        }
    } elseif ($file['size'] > $maxSize) {
        $message = '文件不能超过 300 MiB。';
    } else {
        // Browsers may include a local path; keep only the submitted filename.
        $name = basename(str_replace('\\', '/', $file['name']));

        if (
            $name === '' ||
            $name === '.' ||
            $name === '..' ||
            preg_match('/[\x00-\x1F\x7F]/', $name)
        ) {
            $message = '文件名无效。';
        } else {
            $target = $currentPath . DIRECTORY_SEPARATOR . $name;
            if (file_exists($target)) {
                $message = '当前文件夹已有同名文件，请先删除旧文件或更改上传文件名。';
            } elseif (move_uploaded_file($file['tmp_name'], $target)) {
                $message = '上传成功：' . $name;
                $success = true;
            } else {
                $message = '保存文件失败，请检查存储目录权限。';
            }
        }
    }

    if (strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false) {
        header('Content-Type: application/json; charset=UTF-8');
        http_response_code($success ? 200 : 422);
        echo json_encode(['success' => $success, 'message' => $message], JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
        exit;
    }
}

$entries = [];
foreach (scandir($currentPath) as $name) {
    if ($name === '.' || $name === '..') {
        continue;
    }

    $realEntryPath = realpath($currentPath . DIRECTORY_SEPARATOR . $name);
    $rootPrefix = rtrim($storageRoot, DIRECTORY_SEPARATOR) . DIRECTORY_SEPARATOR;
    if (
        $realEntryPath === false ||
        ($realEntryPath !== $storageRoot && strpos($realEntryPath, $rootPrefix) !== 0)
    ) {
        continue;
    }

    if (is_dir($realEntryPath) || is_file($realEntryPath)) {
        $isDir = is_dir($realEntryPath);
        $entries[] = [
            'name' => $name,
            'is_dir' => $isDir,
            'size' => $isDir ? 0 : (int)filesize($realEntryPath),
            'modified' => (int)filemtime($realEntryPath),
        ];
    }
}

usort($entries, static fn(array $a, array $b): int => strnatcasecmp($a['name'], $b['name']));

$parentDir = $relativeDir === '' ? '' : dirname($relativeDir);
if ($parentDir === '.') {
    $parentDir = '';
}
$folderCount = count(array_filter($entries, static fn(array $entry): bool => $entry['is_dir']));
$fileCount = count($entries) - $folderCount;
$totalSize = array_sum(array_column($entries, 'size'));
$isHttps = isset($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off';
$siteHostname = explode(':', strtolower($_SERVER['HTTP_HOST'] ?? ''), 2)[0];
if (!in_array($siteHostname, ['www.app.com', 'app.com'], true)) {
    $siteHostname = 'www.app.com';
}
$folderName = $relativeDir === '' ? '全部文件' : basename($relativeDir);
?>
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#193b35">
  <title><?= h($folderName) ?> · 文件中转站</title>
  <link rel="stylesheet" href="assets/app.css">
  <script src="assets/app.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">跳到文件列表</a>
  <div class="app-shell">
    <aside class="sidebar" aria-label="站点导航">
      <a class="brand" href="?"><span class="brand-mark"><?= icon('upload') ?></span><span>文件中转站<small>FILE TRANSFER</small></span></a>
      <div class="sidebar-label">工作空间</div>
      <a class="nav-item active" href="?" aria-current="<?= $relativeDir === '' ? 'page' : 'false' ?>"><?= icon('grid') ?> 全部文件 <span><?= count($entries) ?></span></a>
      <a class="nav-item" href="#upload"><?= icon('upload') ?> 上传文件 <?= icon('arrow') ?></a>
      <div class="sidebar-note"><span class="note-symbol"><?= icon('folder') ?></span><h2>让文件，轻松流转。</h2><p>上传到这里，<br>让每一次分享更简单。</p><div class="note-line"></div><small>保留原始文件名 · 按目录存放</small></div>
      <div class="server-status"><span class="status-dot"></span><span>Apache 文件服务<small>HTTP / HTTPS 双协议</small></span></div>
    </aside>

    <main class="workspace" id="main">
      <header class="topbar"><span>我的工作空间 <span class="topbar-slash">/</span> 文件管理</span><span class="connection <?= $isHttps ? 'secure' : 'plain' ?>"><?= icon('shield') ?> <?= $isHttps ? 'HTTPS · 加密连接' : 'HTTP · 普通连接' ?></span></header>
      <div class="page-content">
        <section class="page-heading"><div><span class="eyebrow">YOUR SHARED SPACE</span><h1>文件中转站<span class="heading-dot">.</span></h1><p>集中存放，随时取用。让上传与下载变得简单。</p></div><a class="button primary heading-upload" href="#upload"><?= icon('upload') ?> 上传文件</a></section>

        <section class="stats" aria-label="当前目录概览">
          <article class="stat-card"><span class="stat-icon mint"><?= icon('file') ?></span><div><span>当前目录文件</span><strong><?= $fileCount ?><small>个文件</small></strong></div><span class="stat-index">01</span></article>
          <article class="stat-card"><span class="stat-icon sand"><?= icon('folder') ?></span><div><span>当前目录文件夹</span><strong><?= $folderCount ?><small>个文件夹</small></strong></div><span class="stat-index">02</span></article>
          <article class="stat-card"><span class="stat-icon lilac"><?= icon('grid') ?></span><div><span>当前目录文件合计</span><strong class="size-total"><?= h(formatSize($totalSize)) ?></strong></div><span class="stat-index">03</span></article>
        </section>

        <section class="upload-card" id="upload" aria-labelledby="upload-title">
          <div class="section-label"><h2 id="upload-title">上传到当前目录</h2><span>单个文件最大 300 MiB</span></div>
          <form id="upload-form" method="post" enctype="multipart/form-data" data-max-size="<?= $maxSize ?>">
            <input type="hidden" name="dir" value="<?= h($relativeDir) ?>">
            <div class="dropzone" id="dropzone">
              <span class="upload-illustration"><?= icon('upload') ?></span>
              <div class="dropzone-copy"><h3>把文件拖到这里，即刻上传</h3><p>或选择本地文件，保留原始名称与内容</p></div>
              <label class="button select-button" for="file-input">选择文件 <?= icon('arrow') ?></label>
              <input class="file-input" id="file-input" type="file" name="file" required aria-label="选择要上传的文件">
            </div>
            <div class="upload-footer"><span id="selected-file">保存位置：/<?= h($relativeDir) ?></span><button class="button primary" id="upload-button" type="submit"><?= icon('upload') ?> 开始上传</button></div>
            <div class="upload-progress" id="upload-progress" hidden><div><span id="progress-label" role="status">正在上传…</span><span id="progress-percent">0%</span></div><progress id="progress-bar" max="100" value="0" aria-label="上传进度"></progress></div>
          </form>
          <div class="upload-note"><?= icon('shield') ?> 同名文件不会被覆盖，请在上传前确认文件名。</div>
        </section>

        <div id="message" class="notice <?= $success ? 'success' : 'error' ?>" role="status" <?= $message === '' ? 'hidden' : '' ?>><?= h($message) ?></div>

        <section class="files-card" aria-labelledby="files-title">
          <div class="files-heading"><div><h2 id="files-title"><?= h($folderName) ?> <span class="count-badge"><?= count($entries) ?></span></h2><nav class="breadcrumbs" aria-label="目录路径"><a href="?">全部文件</a><?php $trail = ''; foreach ($parts as $part): $trail = $trail === '' ? $part : $trail . '/' . $part; ?><?= icon('arrow') ?><a href="<?= h(directoryUrl($trail)) ?>"><?= h($part) ?></a><?php endforeach; ?></nav></div><button class="icon-button" id="refresh-button" type="button" aria-label="刷新文件列表" title="刷新文件列表" hidden><?= icon('refresh') ?></button></div>
          <div class="file-tools" id="file-tools" hidden><label class="search-field"><?= icon('search') ?><input id="file-search" type="search" placeholder="搜索当前目录的文件或文件夹" aria-label="搜索当前目录"></label><label class="sort-field">排序<select id="file-sort" aria-label="文件排序"><option value="name">名称 A → Z</option><option value="newest">最近修改</option><option value="size">文件从大到小</option></select></label></div>
          <?php if ($relativeDir !== ''): ?><a class="parent-link" href="<?= h(directoryUrl($parentDir)) ?>"><?= icon('back') ?> 返回上级目录</a><?php endif; ?>
          <div class="table-scroll"><table class="file-table"><thead><tr><th scope="col">名称</th><th scope="col">大小</th><th scope="col">修改时间</th><th scope="col" class="action-column">操作</th></tr></thead><tbody id="file-list">
      <?php foreach ($entries as $entry): ?>
        <?php
          $name = $entry['name'];
          $childPath = $relativeDir === '' ? $name : $relativeDir . '/' . $name;
          $url = $entry['is_dir'] ? directoryUrl($childPath) : '?dir=' . rawurlencode($relativeDir) . '&download=' . rawurlencode($name);
          $extension = strtolower(pathinfo($name, PATHINFO_EXTENSION));
          $fileKind = $entry['is_dir'] ? 'folder' : (in_array($extension, ['zip', 'rar', '7z', 'gz', 'tar'], true) ? 'archive' : (in_array($extension, ['png', 'jpg', 'jpeg', 'gif', 'svg', 'webp'], true) ? 'image' : 'document'));
        ?>
        <tr data-name="<?= h($name) ?>" data-size="<?= $entry['size'] ?>" data-modified="<?= $entry['modified'] ?>"><td><a class="file-name" href="<?= h($url) ?>"><span class="file-icon <?= $fileKind ?>"><?= icon($entry['is_dir'] ? 'folder' : 'file') ?></span><span class="file-label"><?= h($name) ?><small><?= $entry['is_dir'] ? '文件夹' : h($extension === '' ? '文件' : strtoupper($extension) . ' 文件') ?></small></span></a></td><td class="file-size"><?= $entry['is_dir'] ? '—' : h(formatSize($entry['size'])) ?></td><td class="file-date"><?= date('Y-m-d H:i', $entry['modified']) ?></td><td class="action-column"><a class="file-action" href="<?= h($url) ?>" aria-label="<?= h(($entry['is_dir'] ? '打开 ' : '下载 ') . $name) ?>"><?= icon($entry['is_dir'] ? 'arrow' : 'download') ?><span><?= $entry['is_dir'] ? '打开' : '下载' ?></span></a></td></tr>
      <?php endforeach; ?>
          </tbody></table></div>
          <div class="empty-state" id="empty-state" <?= $entries !== [] ? 'hidden' : '' ?>><?= icon('folder') ?><h3 id="empty-title">这里还没有文件</h3><p id="empty-description">上传第一个文件，让分享从这里开始。</p></div>
          <div class="list-footer"><span id="list-count">共 <?= count($entries) ?> 项</span><span>原始文件名 · 自然排序</span></div>
        </section>
        <footer class="page-footer"><span>FILE TRANSFER <span class="footer-dot">·</span> 简单传输，高效共享</span><nav aria-label="访问协议"><a href="http://<?= h($siteHostname) ?>/<?= h(directoryUrl($relativeDir)) ?>" <?= !$isHttps ? 'aria-current="true"' : '' ?>>HTTP</a><span>/</span><a href="https://<?= h($siteHostname) ?>/<?= h(directoryUrl($relativeDir)) ?>" <?= $isHttps ? 'aria-current="true"' : '' ?>>HTTPS</a></nav></footer>
      </div>
    </main>
  </div>
</body>
</html>
