# Harbor parity (original side)

This branch runs the original MMStar evaluation code for the parity experiment of the Harbor MMStar adapter ([harbor-index/adapters#135](https://github.com/harbor-index/adapters/pull/135)).

## Changes from upstream (`88f243a`)

Only two code changes, both marked with `harbor-parity` comments:

- `vlmeval/config.py`: registers `GPT4o_mini` (the `GPT4V` wrapper from `vlmeval/api/gpt.py` with `model='gpt-4o-mini-2024-07-18'`). Upstream lists only local models, so no GPT model can be selected from `run.py`. All other wrapper defaults are unchanged: temperature 0, `max_tokens` 1024, image thumbnailed to 512 px, `detail: low`, no system prompt, 5 tries, 60 s timeout.
- `vlmeval/api/gpt.py`: `GPT4V.generate` no longer asserts `model == 'gpt-4-vision-preview'`. `infer_data_api` calls `generate(image_path=..., prompt=..., dataset=...)`, and only `GPT4V.generate` accepts these arguments.

Everything else (prompt building, image dumping and encoding, request, retry) is upstream code.

## Files in this folder

- `parity_indices.txt`: the 152 MMStar indices of the Harbor parity subset (10% per `l2_category`, seed 42).
- `make_subset.py`: copies those rows from the full `MMStar.tsv` into `$LMUData/MMStar.tsv`, so `run.py` loads the subset as the `MMStar` dataset with no code change.
- `run_parity.sh`: one run (`run.py --data MMStar --model GPT4o_mini --nproc 4 --mode infer`), then scoring.
- `score.py`: accuracy (%) over the 152 rows with the per-row rule from `vlmeval/evaluate/mmstar.py`. `MMStar_eval` itself divides each capability by 250, which only fits the full set.

## Run

Use Python 3.11: `torch==2.1.2` has no wheel for Python 3.12. Use `tiktoken>=0.7.0`, the first release that knows `gpt-4o-mini-2024-07-18`; with an older one, the token count raises inside the retry loop and every answer becomes the fail message. Report `api_failures` from `score.py` with each run (it should be 0).

```bash
git clone -b harbor-parity https://github.com/smsnobin77/MMStar.git && cd MMStar/eval
pip install "torch==2.1.2" "transformers==4.39.2" "numpy<2" "pandas<2.2" requests tqdm "tiktoken>=0.7.0" rich portalocker \
  timeout-decorator pillow openpyxl xlsxwriter huggingface_hub sty tabulate matplotlib seaborn
huggingface-cli download Lin-Chen/MMStar MMStar.tsv --repo-type dataset \
  --revision bc98d668301da7b14f648724866e57302778ab27 --local-dir /tmp/mmstar
python harbor_parity/make_subset.py /tmp/mmstar/MMStar.tsv harbor_parity/LMUData
OPENAI_API_KEY=... bash harbor_parity/run_parity.sh 1    # then 2 and 3
```

For an OpenAI-compatible proxy, also set `OPENAI_API_BASE` to its full chat completions URL (upstream reads this variable).
