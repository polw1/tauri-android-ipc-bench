#!/usr/bin/env python3
"""Raw-cut study on Android phones, with the schedule of the JSON study (json-results/android).

  py raw-results/android/scripts/run_phones.py [--phases rawfull,rawlt,rawltanim] [--variant debug-opt]
        [--out-dir build/out-rawstudy] label=serial ... [key=value ...]

Phases (cutsweep.py PHASES), one log per phone and phase in raw-results/android/:
  rawfull    latency sweep (14 sizes, 1 KiB to 128 KiB), frame sweep and spaced calls   -> <label>.log
  rawlt      per-call blocking without the CSS animation                                  -> <label>-lt.log
  rawltanim  per-call blocking with the main-thread CSS animation                         -> <label>-ltanim.log
key=value settings go to every run (for example ltSizes=8192,16384 sizes=8192,16384 for the blocking passes).
Raw `Channel` messages instead of invoke responses: --out raw-results/android/channel mode=channel.
Streaming (a 1 MiB file in 4-32 KiB Channel messages), CSS animation off and on:
  --phases rawstream,rawstreamanim --out raw-results/android/channel   -> <label>-stream.log, <label>-streamanim.log

The phones run one after another, in the order given; start one call per phone to run them in parallel. The
device serial is replaced by `phone-<label>` in each log. ANDROID_HOME and JAVA_HOME default to the Android
Studio locations on Windows. Build the APK first, from harness/:
  py -X utf8 cutsweep.py setup --platform android
  py -X utf8 cutsweep.py build --platform android --variant debug-opt --out-dir build/out-rawstudy
Keep the phones unlocked, with the screen on.
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys

STUDY = Path(__file__).resolve().parent.parent
HARNESS = STUDY.parent.parent / "harness"
SUFFIX = {"rawfull": "", "rawlt": "-lt", "rawltanim": "-ltanim", "rawstream": "-stream", "rawstreamanim": "-streamanim"}


def android_env():
    env = dict(os.environ)
    if os.name == "nt":
        local = Path(os.environ.get("LOCALAPPDATA", "")) / "Android" / "Sdk"
        studio = Path(r"C:\Program Files\Android\Android Studio\jbr")
        if "ANDROID_HOME" not in env and local.exists():
            env["ANDROID_HOME"] = str(local)
        if "JAVA_HOME" not in env and studio.exists():
            env["JAVA_HOME"] = str(studio)
    return env


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--phases", default="rawfull,rawlt,rawltanim")
    parser.add_argument("--variant", default="debug-opt")
    parser.add_argument("--out-dir", default="build/out-rawstudy", help="built APK, relative to harness/")
    parser.add_argument("--out", type=Path, default=STUDY, help="folder for the logs (default: raw-results/android)")
    parser.add_argument("items", nargs="+", help="label=serial, or key=value settings")
    args = parser.parse_args()
    phases = args.phases.split(",")
    if unknown := [p for p in phases if p not in SUFFIX]:
        sys.exit(f"unknown phases: {', '.join(unknown)}")
    phones, settings = [], []
    for item in args.items:
        key, _, value = item.partition("=")
        if not value:
            sys.exit(f"expected label=serial or key=value, got {item!r}")
        # Phone labels are lower-case words; benchmark settings are camelCase keys of bench.ts readConfig.
        (settings if key in ("mode", "sizes", "shapes", "routes", "rounds", "iters", "warm", "ltSizes",
                             "ltRounds", "ltIters") else phones).append(item)
    if not phones:
        sys.exit("give the phones as label=serial")
    for item in phones:
        label, _, serial = item.partition("=")
        for phase in phases:
            name = label + SUFFIX[phase]
            subprocess.run([sys.executable, "-X", "utf8", "cutsweep.py", "run", "--platform", "android",
                            "--variant", args.variant, "--out-dir", args.out_dir, "--serial", serial,
                            "--label", name, "--out", str(args.out.resolve()), "--phase", phase, *settings],
                           cwd=HARNESS, env=android_env(), check=True)
            log = args.out / f"{name}.log"
            log.write_text(log.read_text(encoding="utf-8").replace(serial, f"phone-{label}"), encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
