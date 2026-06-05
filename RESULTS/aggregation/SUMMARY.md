# Aggregated PS-LLM TSF Results

- Created: `2026-06-05T20:10:03.865452`
- Root: `.`
- Output folder: `./RESULTS/aggregation_v008`
- Parsed result files: `362`
- Bad result files: `0`
- Manifest jobs: `353`
- Done jobs: `340`
- Missing jobs: `13`
- Done fraction: `0.963`

## First Missing Job

| idx | name | expected_result |
| --- | --- | --- |
| 6 | main96_ETTh1_llm_direct_H96 | ./runs_icdm_psllm_parallel/main96/main_ETTh1_model-llm_direct_llm-qwen2p5_1p5b_sem-mlp_mode-M_L96_H96_pat0_sem0_align0_gate0_llm1_fs1.0_noise0.0_seed42/result.json |

## Results by Group

| group | n |
| --- | --- |
| ablation | 70 |
| backbones | 36 |
| debug | 3 |
| fewshot | 100 |
| main96 | 68 |
| noise | 64 |
| semantic | 20 |
| unknown | 1 |

## Main Average by Model

| model | mean_mse | mean_mae | mean_nmae | n_runs |
| --- | --- | --- | --- | --- |
| nlinear | 0.495523 | 0.395945 | 0.426646 | 10 |
| dlinear | 0.501743 | 0.402847 | 0.430356 | 10 |
| itransformer | 0.545685 | 0.409965 | 0.425334 | 10 |
| patchtst | 0.565484 | 0.412294 | 0.424718 | 10 |
| psllm | 1.02393 | 0.596626 | 0.584843 | 9 |
| llm_direct | 1.03191 | 0.619346 | 0.612494 | 9 |
| last | 1.59396 | 0.72212 | 0.785201 | 10 |

## Efficiency Summary

| group | model | llm_name | n_runs | mean_mse | mean_mae | mean_elapsed_sec | mean_total_params | mean_trainable_params |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ablation | psllm | qwen2p5_1p5b | 60 | 1.58497 | 0.789235 | 5624.71 | 1.30198e+09 | 1.55481e+07 |
| ablation | llm_direct | qwen2p5_1p5b | 10 | 1.77133 | 0.84549 | 6404.23 | 1.56193e+09 | 1.82189e+07 |
| backbones | psllm | opt_350m | 4 | 1.51419 | 0.813649 | 4816.25 | 3.33973e+08 | 2.77651e+06 |
| backbones | psllm | smollm2_1p7b | 4 | 1.53596 | 0.791255 | 6141.06 | 1.72202e+09 | 1.06454e+07 |
| backbones | psllm | pythia_1b | 4 | 1.56946 | 0.839046 | 3515.72 | 9.19404e+08 | 1.06454e+07 |
| backbones | psllm | qwen2p5_1p5b_instruct | 4 | 1.57881 | 0.799981 | 7215.77 | 1.55174e+09 | 8.02246e+06 |
| backbones | psllm | tinyllama_1p1b_chat | 4 | 1.61829 | 0.827125 | 5808.29 | 1.04516e+09 | 1.06454e+07 |
| backbones | psllm | opt_1p3b | 4 | 1.76457 | 0.827552 | 4350.94 | 1.3264e+09 | 1.06454e+07 |
| backbones | psllm | pythia_410m | 4 | 1.8784 | 0.862773 | 4958.41 | 3.59222e+08 | 5.39948e+06 |
| backbones | psllm | qwen2p5_0p5b_instruct | 4 | 1.96101 | 0.854073 | 6069.24 | 4.98777e+08 | 4.74374e+06 |
| backbones | psllm | qwen2p5_1p5b | 4 | 2.03428 | 0.89532 | 7305.31 | 1.55174e+09 | 8.02246e+06 |
| debug | patchtst | qwen2p5_0p5b_instruct | 1 | 0.540174 | 0.471034 | 0.667001 | 118752 | 118752 |
| debug | dlinear | qwen2p5_0p5b_instruct | 1 | 0.692501 | 0.537517 | 0.546771 | 18624 | 18624 |
| debug | last | qwen2p5_0p5b_instruct | 1 | 1.52573 | 0.746947 | 0.437653 | 0 | 0 |
| fewshot | dlinear | qwen2p5_1p5b | 20 | 1.03312 | 0.575399 | 74.3254 | 15132 | 15132 |
| fewshot | itransformer | qwen2p5_1p5b | 20 | 1.1249 | 0.621759 | 112.44 | 419022 | 419022 |
| fewshot | patchtst | qwen2p5_1p5b | 20 | 1.15747 | 0.621511 | 114.886 | 508622 | 508622 |
| fewshot | llm_direct | qwen2p5_1p5b | 20 | 2.83919 | 1.11748 | 1410.46 | 1.55174e+09 | 8.02246e+06 |
| fewshot | psllm | qwen2p5_1p5b | 20 | 2.95953 | 1.1477 | 1457.89 | 1.55174e+09 | 8.02246e+06 |
| main96 | nlinear | qwen2p5_1p5b | 10 | 0.495523 | 0.395945 | 501.442 | 8613.6 | 8613.6 |
| main96 | dlinear | qwen2p5_1p5b | 10 | 0.501743 | 0.402847 | 500.847 | 17227.2 | 17227.2 |
| main96 | itransformer | qwen2p5_1p5b | 10 | 0.545685 | 0.409965 | 928.219 | 420415 | 420415 |
| main96 | patchtst | qwen2p5_1p5b | 10 | 0.565484 | 0.412294 | 998.231 | 523839 | 523839 |
| main96 | psllm | qwen2p5_1p5b | 9 | 1.02393 | 0.596626 | 9105.87 | 1.55306e+09 | 9.34163e+06 |
| main96 | llm_direct | qwen2p5_1p5b | 9 | 1.03191 | 0.619346 | 8344.94 | 1.55306e+09 | 9.34163e+06 |
| main96 | last | qwen2p5_1p5b | 10 | 1.59396 | 0.72212 | 17.6775 | 0 | 0 |
| noise | itransformer | qwen2p5_1p5b | 16 | 0.301441 | 0.311702 | 673.587 | 421344 | 421344 |
| noise | patchtst | qwen2p5_1p5b | 16 | 0.305715 | 0.310886 | 689.133 | 533984 | 533984 |
| noise | llm_direct | qwen2p5_1p5b | 16 | 0.725207 | 0.566926 | 4891.18 | 1.55407e+09 | 1.03542e+07 |
| noise | psllm | qwen2p5_1p5b | 13 | 0.73049 | 0.596274 | 4689.87 | 1.55407e+09 | 1.03542e+07 |
| semantic | psllm | qwen2p5_1p5b | 18 | 2.17111 | 0.954733 | 7974.22 | 1.57083e+09 | 8.03539e+06 |
| unknown | psllm | qwen2p5_0p5b_instruct | 1 | 1.48487 | 0.972943 | 12.8681 | 4.96888e+08 | 2.85527e+06 |