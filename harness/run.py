"""Installs the benchmark APK, runs it and collects the log from a device or a throwaway AVD.

Examples:
  python3 run.py --serial <device-serial> --label realme --out ../raw
  python3 run.py --avd <avd-name> --label api29 --out ../raw
"""
import argparse
import datetime
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

SDK = Path(os.environ.get("ANDROID_HOME", str(Path.home() / "Android/Sdk")))
ADB = str(SDK / "platform-tools/adb")
PACKAGE = "com.pdc.cutsweep"


def adb(serial, *args, timeout=60, check=True):
    result = subprocess.run([ADB, "-s", serial, *args], capture_output=True, text=True, timeout=timeout)
    if check and result.returncode:
        raise RuntimeError(f"adb {' '.join(args)}: {result.stdout}{result.stderr}")
    return result.stdout.replace("\r", "")


def prop(serial, name):
    return adb(serial, "shell", "getprop", name).strip()


def boot_avd(avd, port):
    serial = f"emulator-{port}"
    log = open(f"/tmp/cutsweep-{avd}.emulator.log", "w")
    proc = subprocess.Popen(
        [str(SDK / "emulator/emulator"), "@" + avd, "-port", str(port), "-no-window", "-no-boot-anim",
         "-no-audio", "-no-snapshot", "-wipe-data", "-no-metrics", "-gpu", "swiftshader_indirect"],
        stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
    )
    deadline = time.monotonic() + 420
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"emulator exited: {proc.returncode}")
        out = subprocess.run([ADB, "-s", serial, "shell", "getprop", "sys.boot_completed"],
                             capture_output=True, text=True).stdout.strip()
        if out == "1":
            time.sleep(20)  # deixa o sistema assentar após o boot
            return serial, proc
        time.sleep(2)
    raise TimeoutError("AVD boot")


def device_info(serial):
    webview = adb(serial, "shell", "dumpsys", "webviewupdate", check=False)
    current = [line.strip() for line in webview.splitlines() if "Current WebView package" in line]
    thermal = adb(serial, "shell", "dumpsys", "thermalservice", check=False)
    status = [line.strip() for line in thermal.splitlines() if line.strip().startswith("Thermal Status")]
    battery = adb(serial, "shell", "dumpsys", "battery", check=False)
    temp = [line.strip() for line in battery.splitlines() if "temperature" in line]
    return {
        "serial": serial, "model": prop(serial, "ro.product.model"), "sdk": prop(serial, "ro.build.version.sdk"),
        "abi": prop(serial, "ro.product.cpu.abi"), "fingerprint": prop(serial, "ro.build.fingerprint"),
        "webview": current[0] if current else None, "thermal": status[0] if status else None,
        "battery": temp[0] if temp else None,
    }


def run(serial, apk, extras, timeout):
    adb(serial, "install", "-r", "-t", apk, timeout=300)
    adb(serial, "shell", "am", "force-stop", PACKAGE)
    adb(serial, "shell", "input", "keyevent", "224", check=False)
    adb(serial, "shell", "wm", "dismiss-keyguard", check=False)
    args = []
    for key, value in extras.items():
        args += ["--es", key, str(value)]
    out = adb(serial, "shell", "am", "start", "-W", "-n", f"{PACKAGE}/.MainActivity", *args)
    if "Status: ok" not in out and "Complete" not in out:
        raise RuntimeError(out)
    deadline = time.monotonic() + timeout
    text = ""
    last = 0
    while time.monotonic() < deadline:
        time.sleep(5)
        text = adb(serial, "exec-out", "run-as", PACKAGE, "cat", "files/cutsweep.log", check=False)
        lines = text.count("\n")
        if lines != last:
            tail = text.strip().splitlines()[-1][:140] if text.strip() else ""
            print(f"  [{datetime.datetime.now():%H:%M:%S}] {lines} lines · {tail}", flush=True)
            last = lines
        if "\nDONE " in "\n" + text or "\nFAILED " in "\n" + text:
            return text
    raise TimeoutError("benchmark did not finish\n" + text[-2000:])


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--serial")
    group.add_argument("--avd")
    parser.add_argument("--label", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--apk", default=str(Path(__file__).resolve().parent / "build/cutsweep.apk"))
    parser.add_argument("--port", type=int, default=5580)
    parser.add_argument("--timeout", type=int, default=3600)
    parser.add_argument("--keep", action="store_true", help="do not uninstall the app from the device")
    parser.add_argument("extras", nargs="*", help="key=value passed to the benchmark")
    args = parser.parse_args()
    extras = dict(item.split("=", 1) for item in args.extras)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    proc = None
    serial = args.serial
    try:
        if args.avd:
            serial, proc = boot_avd(args.avd, args.port)
        info = device_info(serial)
        info.update(label=args.label, avd=args.avd, extras=extras,
                    apk_sha256=subprocess.check_output(["sha256sum", args.apk], text=True).split()[0],
                    started=datetime.datetime.now().isoformat(timespec="seconds"))
        print(json.dumps(info, ensure_ascii=False), flush=True)
        text = run(serial, args.apk, extras, args.timeout)
        info["finished"] = datetime.datetime.now().isoformat(timespec="seconds")
        info["after"] = device_info(serial)
        (out / f"{args.label}.log").write_text("DEVICE " + json.dumps(info, ensure_ascii=False) + "\n" + text)
        print("saved", out / f"{args.label}.log")
        if "\nFAILED " in "\n" + text:
            sys.exit(1)
    finally:
        if serial and not args.keep and not args.avd:
            adb(serial, "uninstall", PACKAGE, check=False)
        if proc:
            subprocess.run([ADB, "-s", serial, "emu", "kill"], capture_output=True)
            try:
                proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)


if __name__ == "__main__":
    main()
