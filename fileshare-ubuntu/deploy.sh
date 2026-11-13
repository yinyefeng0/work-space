#!/usr/bin/env bash
set -euo pipefail
umask 077

cd "$(dirname "$0")"

if [[ "$(id -u)" -eq 0 ]]; then
  echo "Run this script as a normal user with Docker access; use sudo only for host setup." >&2
  exit 1
fi

if ! command -v docker >/dev/null 2>&1 || ! docker compose version >/dev/null 2>&1; then
  echo "Docker Engine with the Compose plugin is required. Install Docker first; see README.md." >&2
  exit 1
fi

mkdir -p data/mysql data/seafile

if [[ ! -f .env ]]; then
  read -r -p "Initial Seafile admin email [admin@app.com]: " admin_email
  admin_email=${admin_email:-admin@app.com}
  db_root_password=$(openssl rand -hex 32)
  db_password=$(openssl rand -hex 32)
  admin_password=$(openssl rand -hex 20)
  jwt_private_key=$(openssl rand -hex 40)

  cat > .env <<EOF
SEAFILE_SERVER_HOSTNAME=app.com
SEAFILE_SERVER_PROTOCOL=https
TIME_ZONE=Asia/Shanghai
INIT_SEAFILE_ADMIN_EMAIL=${admin_email}
INIT_SEAFILE_ADMIN_PASSWORD=${admin_password}
INIT_SEAFILE_MYSQL_ROOT_PASSWORD=${db_root_password}
SEAFILE_MYSQL_DB_PASSWORD=${db_password}
JWT_PRIVATE_KEY=${jwt_private_key}
EOF
  chmod 600 .env
  printf '\nInitial Seafile admin account\n  Email: %s\n  Password: %s\n\nSave this password now; it is also stored in the protected .env file.\n' "$admin_email" "$admin_password"
else
  echo ".env already exists; keeping existing credentials."
fi

if [[ ! -s certs/app.com.crt || ! -s certs/app.com.key ]]; then
  ./generate-cert.sh
fi

docker compose config --quiet
docker compose pull
docker compose up -d

echo
echo "Deployment started. Follow initialization with: docker compose logs -f seafile"
echo "When initialization completes, open https://app.com"

