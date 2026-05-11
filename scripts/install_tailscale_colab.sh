#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${TAILSCALE_AUTH_KEY:-}" ]]; then
  echo "ERROR: TAILSCALE_AUTH_KEY is empty. Export it first."
  exit 1
fi

TAILSCALE_HOSTNAME="${TAILSCALE_HOSTNAME:-colab-qwen-tts}"

curl -fsSL https://tailscale.com/install.sh | sh

# Start daemon in background for Colab-like environments.
sudo tailscaled --state=/tmp/tailscaled.state --socket=/tmp/tailscaled.sock >/tmp/tailscaled.log 2>&1 &
sleep 4

sudo tailscale --socket=/tmp/tailscaled.sock up \
  --authkey="${TAILSCALE_AUTH_KEY}" \
  --hostname="${TAILSCALE_HOSTNAME}" \
  --accept-routes=false

sudo tailscale --socket=/tmp/tailscaled.sock status
