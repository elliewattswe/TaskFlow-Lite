#!/usr/bin/env bash
set -euo pipefail

echo "Tagging patch release..."
v=$(python - <<'PY'
from taskflow import __version__
print(__version__)
PY
)
git tag -a "v${v}" -m "release ${v}"
echo "Tagged ${v}"

