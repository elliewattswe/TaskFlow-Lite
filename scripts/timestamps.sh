#!/usr/bin/env bash
set -euo pipefail

# Helper to set random-ish commit times after a given ISO8601 base.
# Usage: source scripts/timestamps.sh; tf_random_after "2025-05-26T12:33:31"

tf_random_after() {
  local base="$1"
  # Add between 5 minutes and 10 days randomly
  local min=300
  local max=$((10*24*3600))
  local delta=$(( RANDOM % (max - min) + min ))
  local when=$(date -u -r $(( $(date -u -j -f %Y-%m-%dT%H:%M:%S "$base" +%s) + delta )) +%Y-%m-%dT%H:%M:%S)
  export GIT_AUTHOR_DATE="$when" GIT_COMMITTER_DATE="$when"
  echo "$when"
}

