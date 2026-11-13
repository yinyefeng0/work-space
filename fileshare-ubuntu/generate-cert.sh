#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p certs
chmod 700 certs

if [[ -e certs/app.com.crt || -e certs/app.com.key ]]; then
  echo "Existing certificate material found under certs/. Move it aside before regenerating." >&2
  exit 1
fi

openssl req -x509 -newkey rsa:3072 -sha256 -nodes -days 825 \
  -keyout certs/app.com.key \
  -out certs/app.com.crt \
  -subj "/CN=app.com" \
  -addext "subjectAltName=DNS:app.com" \
  -addext "basicConstraints=critical,CA:FALSE" \
  -addext "keyUsage=critical,digitalSignature,keyEncipherment" \
  -addext "extendedKeyUsage=serverAuth"

chmod 600 certs/app.com.key
chmod 644 certs/app.com.crt
echo "Created certs/app.com.crt and certs/app.com.key (SAN: DNS:app.com)."
echo "Install certs/app.com.crt as a trusted certificate on each client device to remove browser warnings."

