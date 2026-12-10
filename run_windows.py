"""Run the Windows IPC study and generate its Markdown report and CSV."""
from datetime import datetime
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
HARNESS = ROOT / "harness"


def main():
    if sys.platform != "win32":
        sys.exit("Run this WebView2 benchmark on Windows.")
    env = os.environ.copy()
    # Prefer the compiler used for the published study when it is installed.
    if "RUSTUP_TOOLCHAIN" not in env:
        pinned = "1.95.0-x86_64-pc-windows-msvc"
        if pinned in subprocess.check_output(["rustup", "toolchain", "list"], text=True).split():
            env["RUSTUP_TOOLCHAIN"] = pinned

    output = ROOT / "raw-profiles" / "windows" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    output.mkdir(parents=True)
    print(f"Results: {output}", flush=True)
    python = [sys.executable, "-X", "utf8"]
    runner = [*python, "cutsweep.py"]
    subprocess.run([*runner, "setup", "--platform", "windows"], cwd=HARNESS, env=env, check=True)
    subprocess.run([*runner, "matrix", "--platform", "windows", "--build", "--variants", "debug-opt,release",
                    "--phases", "full,lt,ltanim", "--out-dir", "build/out-study", "--label", "win-local",
                    "--out", output], cwd=HARNESS, env=env, check=True)
    logs = [output / f"win-local-{variant}-{phase}.log" for variant in ("debug-opt", "release")
            for phase in ("full", "lt", "ltanim")]
    subprocess.run([*runner, "check", *logs], cwd=HARNESS, env=env, check=True)
    report = output / "analysis.md"
    with report.open("wb") as stream:
        subprocess.run([*python, "analyze.py", output, "--csv", output / "summary.csv"],
                       cwd=HARNESS, env=env, stdout=stream, check=True)
    print(f"Report: {report}\nCSV: {output / 'summary.csv'}")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
    except FileNotFoundError as error:
        sys.exit(str(error))
