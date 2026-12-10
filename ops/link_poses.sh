#!/usr/bin/env bash
# Fedora/Linux local-only pose image links. No image files are bundled.
set -euo pipefail
OPS_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$OPS_DIR/link_poses.py" "$@"
