# Apache 文件中转站

基于 Apache2 + PHP 的文件上传和下载站点，同时提供 **HTTP（80）和 HTTPS（443）**，HTTP 不会自动跳转 HTTPS。两个入口使用相同页面和存储目录。

- 中文响应式界面，支持桌面和手机。
- 选择文件或拖拽上传，显示上传进度、结果及错误原因；每次上传一个文件，最大 300 MiB。
- 文件夹浏览、面包屑、返回上级目录，上传到当前目录。
- 当前目录内搜索，按名称、修改时间或大小排序；显示文件大小及修改时间。
- 保留原始文件名，拒绝覆盖已有同名文件；上传内容存放在网站根目录之外。
- 页面资源全部来自本站，不依赖外部 CDN；关闭 JavaScript 后仍可上传、下载、浏览目录。

## 环境要求

Ubuntu Server、Apache 2.4、PHP 8.0 或更新版本、OpenSSL 1.1.1 或更新版本。以下命令在项目目录中执行。

## 1. 安装依赖

```bash
sudo apt update
sudo apt install apache2 php libapache2-mod-php openssl
sudo a2enmod ssl
```

如果已有 PHP-FPM，请继续使用现有处理器，不要再安装第二套 PHP 处理器。

## 2. 安装页面及创建存储目录

```bash
sudo install -d -m 0755 /var/www/file-transfer/public
sudo cp -r public/. /var/www/file-transfer/public/
sudo chown -R root:root /var/www/file-transfer
sudo find /var/www/file-transfer -type d -exec chmod 755 {} \;
sudo find /var/www/file-transfer -type f -exec chmod 644 {} \;

sudo install -d -o www-data -g www-data -m 0750 /var/lib/file-transfer/files
```

**更新旧版本时也必须复制整个 `public/` 目录**，包括 `assets/app.css` 和 `assets/app.js`，仅替换 `index.php` 会丢失样式和交互。

## 3. 生成 www.app.com / app.com 双域名证书

```bash
bash generate-cert.sh
```

生成文件：

```text
certs/www.app.com.crt    # 自签名服务器证书，可分发给客户端
certs/www.app.com.key    # 私钥，仅供服务器使用
```

证书使用 RSA 3072 位、SHA-256、有效期 365 天，CN 为 `www.app.com`，SAN 同时包含 `www.app.com` 和 `app.com`，并明确设置 `CA:FALSE` 和服务器认证用途。输出文件名保持不变。脚本不会覆盖已有证书；需要重新生成时，先将旧文件安全移走。证书和私钥已通过 `.gitignore` 排除。

将证书安装到 Apache 配置使用的位置：

```bash
sudo install -o root -g root -m 0600 certs/www.app.com.key /etc/ssl/private/file-transfer.key
sudo install -o root -g root -m 0644 certs/www.app.com.crt /etc/ssl/certs/file-transfer.crt
```

这是自签名证书，客户端默认会提示证书不受信任。需要在客户端导入并信任证书才能消除提示；不要分发私钥。证书匹配 `www.app.com` 和 `app.com`，直接通过 IP 访问 HTTPS 会出现域名不匹配提示。替换证书后，需要在客户端重新导入新证书。

## 4. 启用 HTTP 和 HTTPS

```bash
sudo cp deploy/apache-file-transfer.conf /etc/apache2/sites-available/file-transfer.conf
sudo a2ensite file-transfer.conf
sudo apache2ctl configtest
sudo systemctl enable --now apache2
sudo systemctl reload apache2
```

配置中有两个独立的 VirtualHost：80 端口直接提供页面，443 端口提供 TLS 1.2/1.3 加密页面，均使用 `ServerName www.app.com` 和 `ServerAlias app.com`，不需要替换占位符。Ubuntu 的 `/etc/apache2/ports.conf` 通常已包含 `Listen 80` 和 SSL 模块启用后的 `Listen 443`；若自定义过该文件，确认两个监听均存在且没有重复。

开放服务器和网络防火墙的 TCP 80、443 端口。若启用了 UFW，可执行：

```bash
sudo ufw allow 'Apache Full'
```

如果旧站配置另有 HTTP 跳转或 HTTPS 的 HSTS 策略，请一并检查。旧版永久跳转可能被浏览器缓存，可先用 `curl` 验证 HTTP 是否直接返回 `200`。

## 5. 设置客户端域名解析

在内网 DNS 中将 `www.app.com` 和 `app.com` 都指向服务器 IP，或在**每一台访问站点的客户端**的 hosts 文件中添加（将示例 IP 替换为实际地址）：

```text
192.168.1.50 www.app.com app.com
```

- Windows：`C:\Windows\System32\drivers\etc\hosts`
- Linux / macOS：`/etc/hosts`

然后访问：

- HTTP：<http://www.app.com/>
- HTTPS：<https://www.app.com/>
- 也可使用 <http://app.com/> 和 <https://app.com/>。

页面底部可切换 HTTP / HTTPS，保留当前域名（`app.com` 或 `www.app.com`）和目录；顶部标识当前连接协议。该标识只表示传输协议，不代表客户端已信任证书。

## 已部署的旧版本增加 app.com

1. 编辑 `/etc/apache2/sites-available/file-transfer.conf`，在 **80 和 443 两个 VirtualHost** 的 `ServerName www.app.com` 下均添加 `ServerAlias app.com`。
2. 在服务器生成双域名证书，可沿用已有私钥，先保留旧证书备份：

```bash
sudo cp -p /etc/ssl/certs/file-transfer.crt "/etc/ssl/certs/file-transfer.crt.bak-$(date +%Y%m%d-%H%M%S)"
new_cert=$(mktemp)
sudo openssl req -x509 -new -sha256 -days 365 \
  -key /etc/ssl/private/file-transfer.key \
  -out "$new_cert" \
  -subj "/CN=www.app.com" \
  -addext "subjectAltName=DNS:www.app.com,DNS:app.com" \
  -addext "basicConstraints=critical,CA:FALSE" \
  -addext "keyUsage=critical,digitalSignature,keyEncipherment" \
  -addext "extendedKeyUsage=serverAuth" && \
sudo install -o root -g root -m 0644 "$new_cert" /etc/ssl/certs/file-transfer.crt
rm -f -- "$new_cert"
sudo apache2ctl configtest && sudo systemctl reload apache2
```

3. 更新客户端 DNS / hosts，使两个域名指向服务器，并重新导入新证书。Windows 当前用户可执行：

```powershell
certutil -user -addstore Root "C:\Temp\file-transfer.crt"
```

其中 `C:\Temp\file-transfer.crt` 必须是从本服务器复制的新证书。完全退出并重新打开浏览器后再访问。HSTS 域名必须通过有效、受信任的 HTTPS 证书验证。

4. 将新版 `public/index.php` 更新到 `/var/www/file-transfer/public/index.php`，页面底部的协议切换就会保留当前域名。目录中已有文件无需移动。

## 6. 设置上传限制

应用单文件上限为 300 MiB。Apache PHP 模块的配置文件通常为 `/etc/php/<版本>/apache2/php.ini`：

```ini
upload_max_filesize = 300M
post_max_size = 310M
```

```bash
sudo systemctl restart apache2
```

使用 PHP-FPM 时，请修改 `/etc/php/<版本>/fpm/php.ini`，并重启对应 PHP-FPM 服务及 Apache。慢速上传还可能需要调整 `max_input_time`、Apache 或前置代理的超时。

如果仍在 8 MiB 等较小大小失败，请检查实际使用的 PHP 处理器和对应配置文件。前置代理的请求体上限也必须允许至少 310 MiB。

## 创建文件夹

在服务器创建的文件夹会自动显示在页面中：

```bash
sudo install -d -o www-data -g www-data -m 0750 /var/lib/file-transfer/files/shared
```

进入该文件夹后上传的文件会保存到其中。统计卡片只统计当前目录直属文件和文件夹，不递归计算子目录大小。修改时间采用 PHP 配置的服务器时区。

## 本地开发

可用环境变量 `FILE_TRANSFER_STORAGE` 指定本地存储目录，不设置时仍使用 `/var/lib/file-transfer/files`。不要把存储目录放进 `public/`。

```bash
mkdir -p .local-files
FILE_TRANSFER_STORAGE="$PWD/.local-files" php -d upload_max_filesize=300M -d post_max_size=310M -S 127.0.0.1:8080 -t public
```

PHP 内置服务器仅用于本地开发，不提供此项目的 Apache HTTPS 配置。

## 部署注意事项

- 项目无登录功能，能访问站点的人均可上传和下载文件。适用于可信网络；对外提供服务前应配置身份验证和网络访问限制。
- HTTP 上传和下载为明文传输，需要加密时使用 HTTPS。
- 保持私钥仅服务器可读，不要提交至 Git。备份存储目录，并监控磁盘及 PHP 临时目录空间。
- 不要开启 Apache 目录索引。项目通过 PHP 将下载文件作为附件发送，不直接执行上传内容。

## 验证及日志

```bash
sudo apache2ctl configtest
curl --resolve www.app.com:80:127.0.0.1 -I http://www.app.com/
curl --resolve www.app.com:443:127.0.0.1 --cacert certs/www.app.com.crt -I https://www.app.com/
curl --resolve app.com:80:127.0.0.1 --header 'Host: app.com' -I http://app.com/
curl --resolve app.com:443:127.0.0.1 --cacert certs/www.app.com.crt -I https://app.com/
openssl x509 -in certs/www.app.com.crt -noout -subject -dates -ext subjectAltName
sudo tail -f /var/log/apache2/file-transfer-error.log
```

四个 `curl` 请求都应直接返回 `200`，HTTP 不应返回跳转。配置方式参考 [Apache 官方 SSL 文档](https://httpd.apache.org/docs/2.4/en/ssl/ssl_howto.html)。旧版本按上文更新服务器证书后，请将 `--cacert` 参数改为 `/etc/ssl/certs/file-transfer.crt` 或对应的新证书副本。
