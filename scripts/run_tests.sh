#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p reports
echo "Running Django tests with xmlrunner and coverage..."
python3 scripts/execute_protocol.py
echo "Generating coverage HTML..."
coverage html -d reports/coverage_html || true
echo "Done. Reports in reports/"
