#!/usr/bin/env python3
"""Raw-cut study on this Windows machine, with the schedule of the JSON study (json-results/windows).

  py raw-results/windows/scripts/run_windows.py [--phases rawfull,rawlt,rawltanim] [--variants debug-opt,release]
        [--profile] [--label win11-4800h] [--out-dir build/out-rawstudy] [key=value ...]

Full study, one log per build and phase in raw-results/windows/full/ (as json-results/windows/full/):
  rawfull    latency sweep (14 sizes, 1 KiB to 128 KiB), frame sweep and spaced calls -> <label>-<variant>-full.log
  rawlt      per-call blocking without the CSS animation                                -> <label>-<variant>-lt.log
  rawltanim  per-call blocking with the main-thread CSS animation                       -> <label>-<variant>-ltanim.log
Earlier-sweep counterparts of the JSON study:
  --profile   latency sweep of the debug, debug-opt and release builds -> raw-results/windows/<label>-<variant>.log
  --compare   release follow-up just below and at a 16 KiB cut, with UI blocking (CSS off and on) and spaced calls
              -> raw-results/windows/compare/<label>-release-compare.log
  --stream    streaming, a 1 MiB file in 4-32 KiB Channel messages, CSS animation off and on, in the --variants builds
              -> raw-results/windows/stream/<label>-<variant>-stream.log and -streamanim.log

Windows returns invoke responses in the body of the ipc:// request, so the raw cut applies only to
`Channel::send` (mode=channel). key=value settings go to every run. Build first, from harness/:
  py -X utf8 cutsweep.py build --platform windows --variant <variant> --out-dir build/out-rawstudy
Keep the benchmark window visible and in front during the runs.
"""
import argparse
from pathlib import Path
import subprocess
import sys

STUDY = Path(__file__).resolve().parent.parent
HARNESS = STUDY.parent.parent / "harness"
SUFFIX = {"rawfull": "full", "rawlt": "lt", "rawltanim": "ltanim", "rawstream": "stream", "rawstreamanim": "streamanim"}


def run(variant, phase, label, out, out_dir, settings):
    subprocess.run([sys.executable, "-X", "utf8", "cutsweep.py", "run", "--platform", "windows", "--variant", variant,
                    "--out-dir", out_dir, "--label", label, "--out", str(out), "--phase", phase, "mode=channel",
                    *settings], cwd=HARNESS, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--phases", default="rawfull,rawlt,rawltanim", help="empty for none")
    parser.add_argument("--variants", default="debug-opt,release")
    parser.add_argument("--profile", action="store_true", help="latency sweep of the three builds")
    parser.add_argument("--compare", action="store_true", help="release follow-up at the 16 KiB cut")
    parser.add_argument("--stream", action="store_true", help="streaming test (rawstream, rawstreamanim)")
    parser.add_argument("--label", default="win11-4800h")
    parser.add_argument("--out-dir", default="build/out-rawstudy", help="built artifacts, relative to harness/")
    parser.add_argument("settings", nargs="*", help="key=value")
    args = parser.parse_args()
    if sys.platform != "win32":
        sys.exit("Run this WebView2 benchmark on Windows.")
    phases = [p for p in args.phases.split(",") if p]
    if unknown := [p for p in phases if p not in SUFFIX]:
        sys.exit(f"unknown phases: {', '.join(unknown)}")
    for variant in args.variants.split(","):
        for phase in phases:
            run(variant, phase, f"{args.label}-{variant}-{SUFFIX[phase]}", STUDY / "full", args.out_dir, args.settings)
    builds = ["debug", "debug-opt", "release"]
    if args.profile:
        for variant in builds:
            run(variant, "rawfull", f"{args.label}-{variant}", STUDY, args.out_dir, ["ui=0", "sparse=0", *args.settings])
    if args.stream:
        for variant in args.variants.split(","):
            for phase in ("rawstream", "rawstreamanim"):
                run(variant, phase, f"{args.label}-{variant}-{SUFFIX[phase]}", STUDY / "stream", args.out_dir, args.settings)
    if args.compare:
        run("release", "rawfull", f"{args.label}-release-compare", STUDY / "compare", args.out_dir,
            ["sizes=8192,12288,14336,16383,16384", "rounds=3", "ui=0", "sparse=1", "lt=1", "ltAnim=1",
             "ltSizes=8192,12288,16384", *args.settings])


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
