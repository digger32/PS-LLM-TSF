# PS-LLM: Pattern- and Semantics-Augmented LLMs for Time Series Forecasting

Code and aggregated results for the paper *PS-LLM: Pattern- and Semantics-Augmented
Large Language Models for Time Series Forecasting* (anonymized for review).

This repository reproduces a compute-matched benchmark that compares LLM-based
forecasters (PS-LLM and an LLM-direct variant) against numerical baselines
(persistence, NLinear, DLinear, PatchTST-style, iTransformer-style) across nine
multivariate datasets, with ablation, noise-robustness, few-shot, backbone, and
semantic-encoder studies.

## 1. Environment

- Python 3.12, single NVIDIA A100 (40 GB), CUDA 12.4.
- Install dependencies:

```bash
# PyTorch build matching your CUDA:
pip install torch==2.6.0+cu124 torchvision==0.21.0+cu124 torchaudio==2.6.0+cu124 \
    --index-url https://download.pytorch.org/whl/cu124
pip install -r requirements.txt
```

Mixed precision uses bfloat16 on GPUs that support it (falls back to float16, and
to float32 on CPU); this avoids the half-precision overflow seen on the
highest-dimensional datasets.

## 2. Data

Datasets are standard public benchmarks. Download them and place each under
`data_icdm_tsf/<NAME>/` (the loader expects this layout):

- ETT (ETTh1, ETTh2, ETTm1, ETTm2): https://github.com/zhouhaoyi/ETDataset
- Weather, Traffic, Electricity, Exchange, ILI: https://github.com/thuml/Autoformer
  (also mirrored in the Time-Series-Library: https://github.com/thuml/Time-Series-Library)
- M4 (univariate): https://github.com/Mcompetitions/M4-methods

Raw data are not redistributed here due to size.

## 3. Models

Frozen backbones are off-the-shelf public checkpoints loaded from the Hugging Face
hub (e.g. Qwen2.5-1.5B, OPT-350M, SmolLM2-1.7B, Pythia, TinyLlama). Either let them
download automatically or pass a local cache directory with `--hf_root ./hf_models`.

## 4. Reproducing the tables

A single experiment is one call to `run_icdm_psllm.py`. Template:

```bash
python run_icdm_psllm.py --plan single --data_root data_icdm_tsf --hf_root ./hf_models \
  --out_dir runs/main96 --task main --dataset ETTh1 --mode M --model psllm \
  --llm_name qwen2p5_1p5b --semantic_encoder mlp --seq_len 96 --pred_len 96 \
  --batch_size 2 --epochs 6 --patience 3 --d_model 128 --n_layers 2 --n_heads 4 \
  --rank 64 --lr 1e-3 --weight_decay 1e-4 --amp 1 --seed 42 --device auto
```

Per study (vary the flags shown):

- **Main results (Table II):** `--task main --model {last,nlinear,dlinear,patchtst,itransformer,llm_direct,psllm}`, `--pred_len 96` (`--pred_len 24` for ILI).
- **Ablation (Table III):** `--model psllm` with component toggles `--use_pattern/--use_semantic/--use_align/--use_gate/--use_llm {0,1}`; horizons 96 and 336 (24 and 48 for ILI). The `llm_direct` row sets pattern/semantic off.
- **Noise robustness (Table IV):** add `--noise_std {0.0,0.05,0.1,0.2}`.
- **Few-shot (Table V):** add `--fewshot_ratio {0.05,0.1,0.25,0.5,1.0}`.
- **Backbone study (Table VI):** vary `--llm_name {opt_350m,opt_1p3b,pythia_410m,pythia_1b,qwen2p5_0p5b_instruct,qwen2p5_1p5b,qwen2p5_1p5b_instruct,smollm2_1p7b,tinyllama_1p1b_chat}`.
- **Semantic encoder (Table VII):** vary `--semantic_encoder {mlp,bert_tiny,bert_mini,distilbert_base,electra_small}`.
- **Efficiency (Table VIII):** parameter counts and wall-clock time are recorded in each run's `result.json`.

### Full sweep and aggregation

The complete set of jobs is described by a manifest and launched with the parallel
scheduler; unfinished jobs can be resumed without recomputation:

```bash
# launch the full sweep across available GPUs
python launch_icdm_parallel_v2.py
# resume any missing jobs from the manifest
python dynamic_continue_from_job0021.py --start_job_no 1
# (optional) re-run a targeted subset
python run_missing_psllm.py --job_status RESULTS/aggregation/job_status.csv
```

Aggregate all `result.json` files into the paper tables by running `results.ipynb`
(or headless: `jupyter nbconvert --to notebook --execute --inplace results.ipynb`).
The pre-aggregated outputs used in the paper are provided under
`RESULTS/aggregation/` (`all_results.csv`, `job_status.csv`, `SUMMARY.md`, and the
per-study summary CSVs).

### Qualitative forecasts (optional)

Set `PSLLM_SAVE_PREDS=1` when running a config to dump `preds.npz` (`y_true`,
`y_pred`) into the run directory, then plot with `plot_forecast_example.py`.

## 5. Repository layout

```
run_icdm_psllm.py              # single-run training/evaluation entry point
launch_icdm_parallel_v2.py     # multi-GPU parallel scheduler over the manifest
dynamic_continue_from_job0021.py  # resume missing jobs (no recomputation)
run_missing_psllm.py           # targeted re-runner for selected jobs
plot_forecast_example.py       # qualitative forecast figure
results.ipynb                  # aggregation into the paper tables
requirements.txt
RESULTS/aggregation/           # pre-computed aggregated results used in the paper
```

## 6. Notes

- All runs use a single fixed seed (42); cross-seed variation is not reported due to
  the cost of the LLM-based runs.
- Numbers in the paper correspond to the CSVs under `RESULTS/aggregation/`.
