# app.com 文件共享服务（Ubuntu）

项目使用 **Nginx + Seafile CE 14 + MariaDB + Redis**。Nginx 负责 HTTP 到 HTTPS 跳转和 TLS 终止；Seafile、数据库和缓存通过 Docker Compose 运行，数据库与 Redis 不向宿主机发布端口。

## 目录与数据

- `compose.yaml`：应用服务和内部网络
- `nginx/nginx.conf`：Nginx HTTPS 反向代理配置
- `deploy.sh`：在 Ubuntu 首次生成密钥、证书并启动容器
- `certs/`、`.env`、`data/`：运行时生成的私钥、密码和持久化数据，已加入 `.gitignore`

Seafile 官方建议至少 2 GB RAM 和双核 CPU。请为 `/opt/fileshare-ubuntu/data` 做定期离线备份，并同时备份 `.env`；仅备份文件数据而不备份数据库不足以完整恢复服务。

## Ubuntu 部署

先将整个 `fileshare-ubuntu` 文件夹复制到 Ubuntu 服务器，例如 `/opt/fileshare-ubuntu`。确保 DNS 的 `app.com` 指向服务器，防火墙允许 TCP 80/443，并已安装 Docker Engine 与 Compose 插件。Docker 安装方式请按 [Docker 官方 Ubuntu 安装文档](https://docs.docker.com/engine/install/ubuntu/)操作。

然后在服务器执行（root 用户可直接运行；普通用户需有 Docker 权限）：

```bash
cd /opt/fileshare-ubuntu
chmod +x deploy.sh generate-cert.sh
./deploy.sh
```

脚本会在 Ubuntu 上生成有效期 825 天、SAN 为 `DNS:app.com` 的自签名证书，生成数据库、JWT 和首次管理员密码，写入权限为 `600` 的 `.env`，然后拉取镜像并启动服务。它不会覆盖已有 `.env` 或证书；如需重新生成证书，请先备份并移走 `certs/app.com.crt` 和 `certs/app.com.key`，再运行 `./generate-cert.sh`，随后运行 `docker compose up -d --force-recreate nginx`。

首次启动时，Seafile 需要初始化数据库。查看进度：

```bash
docker compose logs -f seafile
```

完成后访问 `https://app.com`。第一次运行 `deploy.sh` 时显示的管理员密码也保存在 `.env` 的 `INIT_SEAFILE_ADMIN_PASSWORD`。请首次登录后更改该密码，并妥善保管 `.env`。

## 自签名证书信任

自签名证书会被浏览器视为不受信任。将 `certs/app.com.crt` 安装到每台客户端设备的受信任根证书存储，再重新打开浏览器。请只在通过可信渠道从服务器取回该文件后安装。证书只对 `app.com` 有效。

## 常用维护命令

```bash
docker compose ps
docker compose logs -f
docker compose restart nginx
docker compose down
```

`docker compose down` 不会删除 `data/`。不要执行 `docker compose down -v`，也不要在没有备份的情况下删除 `data/`。

## 说明

本工作区当前运行于 Windows，未连接到你的 Ubuntu 主机；因此这里只准备了部署项目，容器需在目标 Ubuntu 服务器上启动。Seafile 官方部署说明和外部 Nginx 代理指引：

- [Seafile CE Docker 安装（14.0）](https://manual.seafile.com/14.0/setup/setup_ce_by_docker/)
- [使用其他反向代理（Nginx）](https://manual.seafile.com/latest/setup/use_other_reverse_proxy/)

