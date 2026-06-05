# -*- coding: utf-8 -*-
"""
Targeted re-runner for the remaining unfinished PS-LLM / LLM-direct jobs.

Reads the aggregation `job_status.csv`, selects jobs whose result.json is still
missing, filters them by name prefix (default: noise_ and fewshot_), and runs
each job's exact command sequentially. No deletion, no cleanup.

By default it deliberately SKIPS the main96 jobs: their table cells are already
populated from a duplicate-config run, and re-running the llm_direct ones would
recompute them in bfloat16 and clash with the published fp16 numbers. Pass
--include_main96 only if you really want them.

Usage (run under nohup; see the accompanying command):
    python run_missing_psllm.py --job_status RESULTS/aggregation_v006/job_status.csv
"""

import argparse
import shlex
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import csv


def log(msg):
    print(f"[{datetime.now().isoformat(timespec='seconds')}] {msg}", flush=True)


def load_missing(job_status: Path, prefixes, include_main96):
    rows = []
    with open(job_status, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            has_result = str(r.get("has_result_json", "")).strip().lower() in ("true", "1")
            name = r.get("name", "")
            cmd = r.get("cmd", "")
            if has_result or not cmd:
                continue
            keep = name.startswith(tuple(prefixes))
            if name.startswith("main96_") and include_main96:
                keep = True
            if keep:
                rows.append({"idx": r.get("idx"), "name": name, "cmd": cmd,
                             "expected_result": r.get("expected_result", "")})
    return rows


def already_done(expected_result: str) -> bool:
    if not expected_result:
        return False
    p = Path(expected_result)
    try:
        return p.exists() and p.stat().st_size > 0
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job_status", required=True,
                    help="path to aggregation job_status.csv")
    ap.add_argument("--prefixes", default="noise_,fewshot_",
                    help="comma-separated name prefixes to include")
    ap.add_argument("--include_main96", action="store_true",
                    help="also re-run missing main96 jobs (NOT recommended)")
    ap.add_argument("--dry_run", action="store_true",
                    help="only list the jobs that would run")
    args = ap.parse_args()

    prefixes = [p.strip() for p in args.prefixes.split(",") if p.strip()]
    jobs = load_missing(Path(args.job_status), prefixes, args.include_main96)

    log("=" * 90)
    log(f"job_status : {args.job_status}")
    log(f"prefixes   : {prefixes} | include_main96={args.include_main96}")
    log(f"to run     : {len(jobs)} job(s)")
    for j in jobs:
        log(f"  idx {j['idx']:>4}  {j['name']}")
    log("=" * 90)

    if args.dry_run:
        log("dry_run: nothing executed.")
        return

    done = failed = skipped = 0
    t_all = time.time()

    for i, j in enumerate(jobs, 1):
        if already_done(j["expected_result"]):
            skipped += 1
            log(f"[{i}/{len(jobs)}] SKIP already-done {j['name']}")
            continue

        log(f"[{i}/{len(jobs)}] START {j['name']}")
        t0 = time.time()
        ret = subprocess.run(shlex.split(j["cmd"])).returncode
        dt = (time.time() - t0) / 60.0

        ok = ret == 0 and already_done(j["expected_result"])
        if ok:
            done += 1
            log(f"[{i}/{len(jobs)}] DONE  {j['name']}  ret={ret}  {dt:.1f} min")
        else:
            failed += 1
            log(f"[{i}/{len(jobs)}] FAIL  {j['name']}  ret={ret}  {dt:.1f} min "
                f"(result_present={already_done(j['expected_result'])})")

    log("=" * 90)
    log(f"FINISHED  done={done} failed={failed} skipped={skipped} "
        f"total_time={(time.time() - t_all) / 60.0:.1f} min")
    log("=" * 90)
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
