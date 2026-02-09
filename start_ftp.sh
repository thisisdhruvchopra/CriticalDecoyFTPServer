#!/bin/bash
set -e

ROOT_DIR=$(cd "$(dirname "$0")" && pwd)

if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 is not installed"
  exit 1
fi

python3 -m pip install --user -r "$ROOT_DIR/requirements.txt" >/dev/null 2>&1 || true

export FTP_ROOT=${FTP_ROOT:-$ROOT_DIR/ftp_root}
export FTP_LOG_DIR=${FTP_LOG_DIR:-$ROOT_DIR/logs}
export FTP_BIND=${FTP_BIND:-0.0.0.0}
export FTP_PORT=${FTP_PORT:-21}

nohup python3 "$ROOT_DIR/ftp_server.py" > "$ROOT_DIR/ftp_server.log" 2>&1 &

disown || true

sleep 2
echo "FTP server running. Log: $ROOT_DIR/ftp_server.log"
