#!/bin/bash
set -e
cd "$(dirname "$0")"

TARGET="$1"

case "$TARGET" in
    blue)
        PORT=5001
        VERSION=0.1.0
        ;;
    green)
        PORT=5002
        VERSION=0.2.0
        ;;
    *)
        echo "Usage: bash switch.sh blue|green"
        exit 1
        ;;
esac

echo "Checking $TARGET health..."

HEALTH=$(curl -fsS --max-time 2 "http://localhost:$PORT/health")

echo "$HEALTH"

echo "$HEALTH" | python3 -c '
import json, sys
data = json.load(sys.stdin)
sys.exit(0 if data.get("status") == "ok"
         and data.get("version") == sys.argv[1] else 1)
' "$VERSION"

cp deploy/default.conf deploy/default.conf.bak

cat > deploy/default.conf <<CONF
server {
    listen 80;
    location / {
        proxy_pass http://$TARGET:5000;
    }
}
CONF

if sudo docker exec proxy nginx -t &&
   sudo docker exec proxy nginx -s reload; then
    echo "Switched to $TARGET successfully"
else
    mv deploy/default.conf.bak deploy/default.conf
    exit 1
fi

rm -f deploy/default.conf.bak
