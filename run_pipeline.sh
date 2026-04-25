#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Full reproducibility pipeline for the Intervener-Complexity project.
# Runs in under 2 minutes on a typical laptop.
# ---------------------------------------------------------------------------
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

echo "============================================================"
echo "  Empirical Distribution of Intervener Complexity (CGS410)"
echo "============================================================"

# ---------------------------------------------------------------------------
# 1. Sanity-check Python environment
# ---------------------------------------------------------------------------
if ! command -v python >/dev/null 2>&1; then
  echo "ERROR: 'python' not found in PATH." >&2
  exit 1
fi

PY_VERSION="$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')"
echo "[step 0/3] Python version: ${PY_VERSION}"

# ---------------------------------------------------------------------------
# 2. Download the 10 PUD treebanks (skipped if already present)
# ---------------------------------------------------------------------------
echo ""
echo "[step 1/3] Downloading Parallel Universal Dependencies treebanks ..."
python src/download_data.py

# ---------------------------------------------------------------------------
# 3. Run the intervener analysis
# ---------------------------------------------------------------------------
echo ""
echo "[step 2/3] Running intervener analysis ..."
python src/intervener_analysis.py --data-dir data/UD --out-dir results

# ---------------------------------------------------------------------------
# 4. Generate figures + statistical tests
# ---------------------------------------------------------------------------
echo ""
echo "[step 3/3] Generating figures and running hypothesis tests ..."
python src/generate_figures.py --results-dir results --figures-dir figures

echo ""
echo "============================================================"
echo "  ✓ Pipeline complete"
echo "------------------------------------------------------------"
echo "  Results : $ROOT/results/"
echo "  Figures : $ROOT/figures/"
echo "  Stats   : $ROOT/results/statistical_tests.txt"
echo "============================================================"
