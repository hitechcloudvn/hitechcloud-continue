#!/usr/bin/env bash
# Load the shipped MCP block with the real Continue CLI (`cn`) in a throwaway HOME and check that it
# reaches the HiTechCloud MCP server: with a deliberately invalid token the server must answer
# invalid_token / unauthorized, which proves the block, the secret lookup and the transport work.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export HOME="$tmp"
export CONTINUE_CLI_ENABLE_TELEMETRY=false
mkdir -p "$HOME/.continue" "$HOME/ws"
python3 -I "$root/scripts/install.py" global --no-skills >/dev/null
printf 'HITECHCLOUD_TOKEN=hbuat_ci-probe\n' > "$HOME/.continue/.env"
cat > "$HOME/.continue/config.yaml" <<YAML
name: ci-probe
version: 0.0.1
schema: v1
models:
  - name: probe
    provider: openai
    model: probe-model
    apiBase: https://ai-hub.hitechcloud.vn/gateway/v1
    apiKey: sk-invalid-ci-probe
    roles: [chat]
mcpServers:
  - uses: file://$HOME/.continue/mcpServers/hitechcloud.yaml
YAML
cd "$HOME/ws"
out="$(timeout 120 cn --config "$HOME/.continue/config.yaml" -p "say hi" 2>&1 || true)"
echo "$out" | head -5
if echo "$out" | grep -q 'HiTechCloud: Streamable HTTP error' && echo "$out" | grep -Eq 'invalid_token|unauthorized'; then
  echo "cn loaded the HiTechCloud block and the server rejected the invalid token as expected."
else
  echo "Unexpected cn output" >&2
  exit 1
fi
