#!/usr/bin/env bash
set -euo pipefail

if ! command -v gh >/dev/null 2>&1; then
  echo "gh CLI is required"
  exit 1
fi

if [[ -z "${1:-}" ]]; then
  echo "Usage: $0 <owner/repo>"
  exit 1
fi

REPO="$1"
LABEL_FILE=".github/labels.yml"

python3 - <<'PY'
import json
import yaml
from pathlib import Path
labels = yaml.safe_load(Path('.github/labels.yml').read_text())
Path('/tmp/labels.json').write_text(json.dumps(labels))
print('prepared /tmp/labels.json')
PY

jq -c '.[]' /tmp/labels.json | while read -r label; do
  name=$(echo "$label" | jq -r '.name')
  color=$(echo "$label" | jq -r '.color')
  desc=$(echo "$label" | jq -r '.description')
  gh label create "$name" --repo "$REPO" --color "$color" --description "$desc" --force
  echo "synced: $name"
done
