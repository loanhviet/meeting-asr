#!/usr/bin/env bash
# One command to run the app locally: API on :8000 and web on :3000. Ctrl+C stops both.
#   ./scripts/dev.sh
set -euo pipefail
cd "$(dirname "$0")/.."

if ss -ltn 2>/dev/null | grep -qE ':(8000|3000)\b'; then
  echo "Port 8000 or 3000 is already in use. Stop the old servers first." >&2
  exit 1
fi

# Each server gets its own process group so stopping kills every child (npm -> next -> node).
setsid .venv/bin/meeting-asr serve &
api=$!
setsid npm --prefix web run dev &
web=$!
stop() {
  trap - INT TERM EXIT
  kill -- "-$api" "-$web" 2>/dev/null || true
  wait 2>/dev/null || true
}
trap stop INT TERM EXIT

echo "Waiting for the app..."
for _ in $(seq 1 60); do
  if curl -sf http://127.0.0.1:3000/api/health 2>/dev/null | grep -q '"status":"ok"'; then
    echo "Ready: http://127.0.0.1:3000  (Ctrl+C to stop)"
    break
  fi
  sleep 2
done
wait -n # if either server dies, stop the other one too
