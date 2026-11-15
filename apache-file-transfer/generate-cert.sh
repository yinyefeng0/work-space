#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
command -v openssl >/dev/null || { echo "OpenSSL is required." >&2; exit 1; }
umask 077
mkdir -p certs
chmod 700 certs

if [[ -e certs/www.app.com.crt || -e certs/www.app.com.key ]]; then
  echo "Certificate material already exists in certs/. Move it aside before regenerating." >&2
  exit 1
fi

# Work in a private temporary directory; failed generation leaves no partial key.
work_dir=$(mktemp -d certs/.generate-XXXXXX)
trap 'rm -f -- "$work_dir/server.key" "$work_dir/server.crt"; rmdir -- "$work_dir"' EXIT

openssl req -x509 -newkey rsa:3072 -sha256 -nodes -days 365 \
  -keyout "$work_dir/server.key" \
  -out "$work_dir/server.crt" \
  -subj "/CN=www.app.com" \
  -addext "subjectAltName=DNS:www.app.com,DNS:app.com" \
  -addext "basicConstraints=critical,CA:FALSE" \
  -addext "keyUsage=critical,digitalSignature,keyEncipherment" \
  -addext "extendedKeyUsage=serverAuth"

chmod 600 "$work_dir/server.key"
chmod 644 "$work_dir/server.crt"
# Refuse to overwrite material created by a concurrent invocation.
ln "$work_dir/server.key" certs/www.app.com.key
ln "$work_dir/server.crt" certs/www.app.com.crt
echo "Created certs/www.app.com.crt and certs/www.app.com.key (valid for 365 days)."
echo "SAN: DNS:www.app.com,DNS:app.com. Trust the certificate on clients before using HTTPS."
