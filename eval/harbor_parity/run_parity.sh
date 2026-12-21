#!/usr/bin/env bash
# One original-side parity run. Usage: bash harbor_parity/run_parity.sh <run number>
# Needs OPENAI_API_KEY. For an OpenAI-compatible proxy, also set
# OPENAI_API_BASE to its full chat completions URL
# (for example https://app.ppapi.ai/v1/chat/completions).
set -euo pipefail
RUN=${1:?run number}
cd "$(dirname "$0")/.."
export LMUData=${LMUData:-$PWD/harbor_parity/LMUData}
test -f "$LMUData/MMStar.tsv" || { echo "run make_subset.py first"; exit 1; }
python run.py --data MMStar --model GPT4o_mini --nproc 4 --mode infer \
  --work-dir "harbor_parity/runs/run$RUN"
python harbor_parity/score.py "harbor_parity/runs/run$RUN/GPT4o_mini/GPT4o_mini_MMStar.xlsx" \
  | tee "harbor_parity/runs/run$RUN/score.json"
