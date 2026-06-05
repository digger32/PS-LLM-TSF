# -*- coding: utf-8 -*-
"""
Build the qualitative forecast figure (Fig. 3) from saved predictions.

Inputs are two preds.npz files produced by run_icdm_psllm.py when launched with
PSLLM_SAVE_PREDS=1 (each holds y_true and y_pred of shape [windows, H, C]).

Example:
    python plot_forecast_example.py \
        --psllm   runs_icdm_psllm_parallel/main96/<psllm_run>/preds.npz \
        --baseline runs_icdm_psllm_parallel/main96/<patchtst_run>/preds.npz \
        --baseline_name PatchTST --channel 0 --window 0 \
        --out fig_forecast.pdf
"""
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--psllm", required=True)
    ap.add_argument("--baseline", required=True)
    ap.add_argument("--baseline_name", default="PatchTST")
    ap.add_argument("--channel", type=int, default=0)
    ap.add_argument("--window", type=int, default=0)
    ap.add_argument("--out", default="fig_forecast.pdf")
    args = ap.parse_args()

    a = np.load(args.psllm)
    b = np.load(args.baseline)
    yt = a["y_true"][args.window, :, args.channel]
    yp_psllm = a["y_pred"][args.window, :, args.channel]
    yp_base = b["y_pred"][args.window, :, args.channel]
    h = np.arange(len(yt))

    plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.linewidth": 0.6})
    fig, ax = plt.subplots(figsize=(3.4, 2.3))
    ax.plot(h, yt, color="black", lw=1.4, label="Ground truth")
    ax.plot(h, yp_base, color="#2471a3", lw=1.1, ls="--", label=args.baseline_name)
    ax.plot(h, yp_psllm, color="#c0392b", lw=1.1, ls="-.", label="PS-LLM")
    ax.set_xlabel("Forecast step")
    ax.set_ylabel("Normalized value")
    ax.grid(True, ls=":", lw=0.4, alpha=0.6)
    ax.legend(fontsize=6.5, frameon=True, framealpha=0.9)
    plt.tight_layout(pad=0.3)
    plt.savefig(args.out, bbox_inches="tight")
    print("wrote", args.out)


if __name__ == "__main__":
    main()
