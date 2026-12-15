#!/usr/bin/env python3
"""Builds and runs the JSON-cut benchmark on Android, Windows, macOS, iOS and Linux, in three build variants.

  python3 cutsweep.py setup  [--platform P]
  python3 cutsweep.py build  --platform P --variant V
  python3 cutsweep.py run    --platform P --variant V --label L [target] [--phase PHASE] [key=value ...]
  python3 cutsweep.py matrix --platform P --label L [target] [--variants ...] [--build] [key=value ...]
  python3 cutsweep.py check  LOG [LOG ...]

Platforms: android, linux, windows, macos, ios (default: this host's desktop platform).
Variants:
  debug      Cargo dev profile as is (opt-level 0, debug assertions on)
  debug-opt  dev profile with CARGO_PROFILE_DEV_OPT_LEVEL=3, _DEBUG_ASSERTIONS=false, _OVERFLOW_CHECKS=false
             (the setting of the delivered Android measurements, which came from [profile.dev] in Cargo.toml)
  release    Cargo release profile; Android: signed release APK (not debuggable)
Targets: android --serial S | --avd NAME;  ios --device UDID | --simulator NAME-or-UDID;  desktop: none.

Every run gets a run id. The app writes the log through the `bench_log` command in one batch per round, and
the runner deletes the previous log before the launch, then checks the run id, the variant, the Cargo profile
reported by the binary (OPT_LEVEL, DEBUG, cfg!(debug_assertions)), the DONE line and the sample count. A run
that fails a check is kept as <label>.rejected.log and the command exits with status 1.
"""
import argparse
from collections import Counter
import datetime
import hashlib
import io
from itertools import product
import json
import os
from pathlib import Path
import platform as host_platform
import re
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
import uuid

HERE = Path(__file__).resolve().parent
PACKAGE = "com.pdc.cutsweep"
TAURI_VERSION = "2.13.0"
# SHA-256 of tauri-2.13.0.crate on crates.io (the same value as the registry index checksum).
TAURI_CRATE_SHA256 = "ad570590a6620bd7a767910958cdc581308bef2ccae4a2b794f0347aa5169b75"
NODE_DEPS = {"@tauri-apps/cli": "2.13.0", "esbuild": "0.28.2"}

PLATFORMS = ["android", "linux", "windows", "macos", "ios"]
DESKTOP = {"linux", "windows", "macos"}
VARIANTS = ["debug", "debug-opt", "release"]
DEBUG_OPT_ENV = {
    "CARGO_PROFILE_DEV_OPT_LEVEL": "3",
    "CARGO_PROFILE_DEV_DEBUG_ASSERTIONS": "false",
    "CARGO_PROFILE_DEV_OVERFLOW_CHECKS": "false",
}
# What the binary must report for each variant (bench_config -> ENV.build).
EXPECTED = {
    "debug": {"profile": "debug", "opt_level": "0", "debug_assertions": True},
    "debug-opt": {"profile": "debug", "opt_level": "3", "debug_assertions": False},
    "release": {"profile": "release", "opt_level": "3", "debug_assertions": False},
}
ANDROID_DEBUGGABLE = {"debug": True, "debug-opt": True, "release": False}
# Latency sweep of the profile study (CONSENSO-8): 8–128 KiB, both shapes, 3 paired rounds.
PROFILE_SIZES = "8192,12288,16384,24576,32768,49152,65536,98304,131072"
# Raw-cut study (MAX_RAW_DIRECT_EXECUTE_THRESHOLD, 1,024 bytes in Tauri 2.13.0). It mirrors the JSON study with
# every size scaled by 1,024 / 8,192: 14 sizes from the current cut, 1 KiB to 128 KiB (JSON: 8 KiB to 1 MiB).
RAW_SIZES = "1024,1536,2048,3072,4096,6144,8192,12288,16384,24576,32768,49152,65536,131072"
# Per-call blocking: just below the proposed raw cut and at it, as the JSON study did at 32 and 64 KiB.
RAW_LT_SIZES = "8192,16384"
RAW_ROUTES = {"rawdirect", "rawfetch"}
# Chunk sizes of the streaming test: 4 KiB as in Tauri's Channel example, and the powers of two around the cut.
RAW_STREAM_CHUNKS = "4096,8192,16384,32768"
ANDROID_LOG = f"/sdcard/Android/data/{PACKAGE}/files/Documents/cutsweep/cutsweep.log"
IOS_LOG = "Documents/cutsweep/cutsweep.log"
EXE = ".exe" if os.name == "nt" else ""


def host():
    return {"Linux": "linux", "Darwin": "macos", "Windows": "windows"}.get(host_platform.system(), "linux")


def say(*parts):
    print(f"[{datetime.datetime.now():%H:%M:%S}]", *parts, flush=True)


def sh(cmd, cwd=None, env=None, check=True, capture=False, timeout=None):
    """Runs a command. Without capture the output streams to the terminal."""
    shown = " ".join(str(c) for c in cmd)
    say("$", shown if len(shown) < 300 else shown[:300] + " …")
    result = subprocess.run([str(c) for c in cmd], cwd=cwd, env=env, text=True, timeout=timeout,
                            capture_output=capture, encoding="utf-8", errors="replace")
    if check and result.returncode:
        detail = (result.stdout or "")[-3000:] + (result.stderr or "")[-3000:] if capture else ""
        sys.exit(f"command failed ({result.returncode}): {shown}\n{detail}")
    return result


def out(cmd, **kw):
    return sh(cmd, capture=True, **kw).stdout.strip()


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


# ---------------------------------------------------------------- project setup

def node_tool(build):
    cli = build / "node_modules/@tauri-apps/cli/tauri.js"
    if not node_ok(build) or not (build / "tauri-patched/Cargo.toml").exists():
        sys.exit(f"{build} is missing files: run `python3 cutsweep.py setup` (it repairs the build directory)")
    return cli


def node_ok(build):
    """The Tauri CLI (with its native module) and esbuild load."""
    cli = build / "node_modules/@tauri-apps/cli/tauri.js"
    if not cli.exists():
        return False
    probe = subprocess.run(["node", cli, "--version"], cwd=build, capture_output=True, text=True)
    loads = subprocess.run(["node", "-e", "require('esbuild')"], cwd=build, capture_output=True, text=True)
    return probe.returncode == 0 and TAURI_VERSION in probe.stdout and loads.returncode == 0


def touch_tree(root):
    """Gives extracted files the current time. Windows Storage Sense deletes files with old timestamps from
    %TEMP% (npm packs files as 1985, crates keep their publish time), which breaks a build directory there."""
    now = time.time()
    for dirpath, _, names in os.walk(root):
        for name in names:
            os.utime(os.path.join(dirpath, name), (now, now))


def apply_patch(root, patch_text):
    """Applies a unified diff with exact context (fuzz 0). Avoids depending on `patch` or `git` on Windows."""
    files = re.split(r"^--- ", patch_text, flags=re.M)[1:]
    for block in files:
        header, _, body = block.partition("\n")
        target = body.split("\n", 1)[0]
        assert target.startswith("+++ "), target
        path = root / target[4:].split("\t")[0].split("/", 1)[1]
        text = path.read_text(encoding="utf-8")
        for hunk in re.split(r"^@@ [^\n]*@@[^\n]*\n", body.split("\n", 1)[1], flags=re.M)[1:]:
            old, new = [], []
            for line in hunk.split("\n"):
                if line.startswith("-"):
                    old.append(line[1:])
                elif line.startswith("+"):
                    new.append(line[1:])
                elif line.startswith(" ") or line == "":
                    old.append(line[1:])
                    new.append(line[1:])
            while old and new and old[-1] == "" and new[-1] == "":
                old.pop()
                new.pop()
            before, after = "\n".join(old) + "\n", "\n".join(new) + "\n"
            if text.count(before) != 1:
                sys.exit(f"patch does not apply to {path} ({text.count(before)} matches)")
            text = text.replace(before, after)
        with open(path, "w", encoding="utf-8", newline="\n") as f:  # Path.write_text(newline=) needs 3.10
            f.write(text)


def crate_files(dest):
    """Files of the extracted crate, without the markers and the Gradle outputs of Android builds."""
    return sum(1 for f in dest.rglob("*") if f.is_file() and not f.name.startswith(".cutsweep-")
               and not {"build", ".gradle"} & set(f.relative_to(dest).parts[2:3]))


def patched_tauri(build):
    dest = build / "tauri-patched"
    marker, files = dest / ".cutsweep-patched", dest / ".cutsweep-files"
    if marker.exists() and files.exists() and marker.read_text() == sha256(HERE / "tauri-bench.patch"):
        if crate_files(dest) == int(files.read_text()):
            return
    # Missing, incomplete (interrupted setup) or patched with another version of tauri-bench.patch.
    shutil.rmtree(dest, ignore_errors=True)
    url = f"https://static.crates.io/crates/tauri/tauri-{TAURI_VERSION}.crate"
    say("download", url)
    data = urllib.request.urlopen(url, timeout=120).read()
    if hashlib.sha256(data).hexdigest() != TAURI_CRATE_SHA256:
        sys.exit("tauri crate checksum mismatch")
    tmp = build / "tauri-download"
    shutil.rmtree(tmp, ignore_errors=True)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        tar.extractall(tmp, filter="data") if sys.version_info >= (3, 12) else tar.extractall(tmp)
    apply_patch(tmp / f"tauri-{TAURI_VERSION}", (HERE / "tauri-bench.patch").read_text(encoding="utf-8"))
    (tmp / f"tauri-{TAURI_VERSION}").rename(dest)
    shutil.rmtree(tmp)
    if not (dest / "Cargo.toml").exists():
        sys.exit(f"{dest} is incomplete")
    touch_tree(dest)
    (dest / ".cutsweep-files").write_text(str(crate_files(dest)))
    marker.write_text(sha256(HERE / "tauri-bench.patch"))


def sync_sources(build, platform):
    """Copies the harness sources into the generated project (on every build)."""
    app = build / "src-tauri"
    for d in ["src", "icons", "capabilities"]:
        (app / d).mkdir(parents=True, exist_ok=True)
    (build / "dist").mkdir(exist_ok=True)
    for name in ["Cargo.toml", "tauri.conf.json", "build.rs"]:
        shutil.copyfile(HERE / name, app / name)
    if not (app / "Cargo.lock").exists() or sha256(app / "Cargo.lock") != sha256(HERE / "Cargo.lock"):
        shutil.copyfile(HERE / "Cargo.lock", app / "Cargo.lock")
    shutil.copyfile(HERE / "lib.rs", app / "src/lib.rs")
    shutil.copyfile(HERE / "main.rs", app / "src/main.rs")
    shutil.copyfile(HERE / "capabilities.json", app / "capabilities/main.json")
    for icon in (HERE / "icons").glob("icon*.*"):
        shutil.copyfile(icon, app / "icons" / icon.name)
    for icon in (HERE / "icons").glob("[0-9]*.png"):
        shutil.copyfile(icon, app / "icons" / icon.name)
    if platform == "android":
        android = app / "gen/android/app"
        if android.exists():
            kotlin = android / "src/main/java/com/pdc/cutsweep"
            shutil.copyfile(HERE / "MainActivity.kt", kotlin / "MainActivity.kt")
            shutil.copyfile(HERE / "cutsweep-rules.pro", android / "cutsweep-rules.pro")
    # Frontend: bench.ts bundled once for every WebView (chrome61 syntax also runs on WebKit and WebView2).
    script = ("require('esbuild').buildSync({entryPoints: [process.argv[1]], bundle: true, format: 'iife', "
              "target: 'chrome61', logLevel: 'warning', outfile: process.argv[2]})")
    sh(["node", "-e", script, HERE / "bench.ts", build / "dist/bench.js"], cwd=build)
    (build / "dist/index.html").write_text(
        '<!doctype html>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width">\n'
        '<title>CutSweep</title>\n<p id="status">iniciando</p>\n<script src="bench.js"></script>\n')


def cmd_setup(args):
    build = args.build_dir
    build.mkdir(parents=True, exist_ok=True)
    (build / "package.json").write_text(json.dumps({"private": True, "devDependencies": NODE_DEPS}, indent=2))
    if not node_ok(build):
        shutil.rmtree(build / "node_modules", ignore_errors=True)
        sh(["npm.cmd" if os.name == "nt" else "npm", "install", "--no-audit", "--no-fund"], cwd=build)
        if not node_ok(build):
            sys.exit("the Tauri CLI or esbuild does not load after npm install")
        touch_tree(build / "node_modules")
    patched_tauri(build)
    sync_sources(build, args.platform)
    cli = node_tool(build)
    env = tool_env(args.platform)
    if args.platform == "android" and not (build / "src-tauri/gen/android").exists():
        sh(["node", cli, "android", "init", "--ci"], cwd=build, env=env)
        sync_sources(build, "android")
    if args.platform == "ios" and not (build / "src-tauri/gen/apple").exists():
        sh(["node", cli, "ios", "init", "--ci"], cwd=build, env=env)
    say("SETUP_OK", build)


# ---------------------------------------------------------------- build

def android_env():
    sdk = Path(os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT") or Path.home() / "Android/Sdk")
    if not sdk.exists():
        sys.exit("set ANDROID_HOME to the Android SDK")
    ndk = os.environ.get("NDK_HOME")
    if not ndk:
        versions = sorted((sdk / "ndk").glob("*"), key=lambda p: [int(x) if x.isdigit() else 0 for x in p.name.split(".")])
        if not versions:
            sys.exit("set NDK_HOME (no NDK under $ANDROID_HOME/ndk)")
        ndk = str(versions[-1])
    java = os.environ.get("JAVA_HOME")
    if not java:
        for candidate in ["/opt/android-studio/jbr", "/Applications/Android Studio.app/Contents/jbr/Contents/Home",
                          str(Path.home() / "android-studio/jbr")]:
            if Path(candidate).exists():
                java = candidate
                break
    if not java:
        sys.exit("set JAVA_HOME to a JDK 17+")
    return {"ANDROID_HOME": str(sdk), "NDK_HOME": ndk, "JAVA_HOME": java}


def tool_env(platform, variant=None, build_id=None):
    env = dict(os.environ)
    # The variant decides the profile: drop any CARGO_PROFILE_* inherited from the shell.
    dropped = sorted(k for k in env if k.startswith("CARGO_PROFILE_"))
    for key in dropped:
        del env[key]
    if dropped:
        say("ignoring", ", ".join(dropped))
    if platform == "android":
        env.update(android_env())
        env["PATH"] = str(Path(env["JAVA_HOME"]) / "bin") + os.pathsep + env["PATH"]
    if variant == "debug-opt":
        env.update(DEBUG_OPT_ENV)
    if variant:
        env["CUTSWEEP_VARIANT"] = variant
        env["CUTSWEEP_BUILD_ID"] = build_id
    env["CARGO_TERM_COLOR"] = "never"
    return env


def build_tools(sdk):
    versions = sorted((Path(sdk) / "build-tools").glob("*"), key=lambda p: [int(x) if x.isdigit() else 0 for x in re.split(r"[.-]", p.name)])
    if not versions:
        sys.exit("Android build-tools missing")
    return versions[-1]


def android_debuggable(apk, tools):
    badging = out([tools / ("aapt2" + EXE), "dump", "badging", apk])
    return bool(re.search(r"^application-debuggable$", badging, re.M))


def sign_release(build, unsigned, dest, env):
    tools = build_tools(env["ANDROID_HOME"])
    keystore = build / "cutsweep-release.jks"
    if not keystore.exists():
        # A throwaway key: the APK only has to be installable for the benchmark.
        sh([Path(env["JAVA_HOME"]) / "bin" / ("keytool" + EXE), "-genkeypair", "-keystore", keystore,
            "-storepass", "cutsweep", "-keypass", "cutsweep", "-alias", "cutsweep", "-keyalg", "RSA",
            "-keysize", "2048", "-validity", "3650", "-dname", "CN=cutsweep benchmark"], env=env)
    aligned = dest.with_suffix(".aligned.apk")
    sh([tools / ("zipalign" + EXE), "-f", "-p", "4", unsigned, aligned])
    apksigner = tools / ("apksigner.bat" if os.name == "nt" else "apksigner")
    sh([apksigner, "sign", "--ks", keystore, "--ks-pass", "pass:cutsweep", "--out", dest, aligned], env=env)
    aligned.unlink()
    sh([apksigner, "verify", dest], env=env)


def git_state():
    try:
        head = out(["git", "-C", HERE, "rev-parse", "HEAD"])
        dirty = bool(out(["git", "-C", HERE, "status", "--porcelain", "--", "."]))
        return {"commit": head, "dirty": dirty}
    except SystemExit:
        return {"commit": None, "dirty": None}
    except FileNotFoundError:
        return {"commit": None, "dirty": None}


def sources_hash():
    digest = hashlib.sha256()
    for name in ["Cargo.toml", "Cargo.lock", "lib.rs", "main.rs", "build.rs", "bench.ts", "tauri.conf.json",
                 "capabilities.json", "MainActivity.kt", "cutsweep-rules.pro", "tauri-bench.patch"]:
        digest.update(name.encode() + b"\0" + (HERE / name).read_bytes())
    return digest.hexdigest()


def version(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    except FileNotFoundError:
        return None


def cmd_build(args):
    build, platform, variant = args.build_dir, args.platform, args.variant
    cli = node_tool(build)
    sync_sources(build, platform)
    build_id = f"{platform}-{variant}-{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}-{uuid.uuid4().hex[:6]}"
    env = tool_env(platform, variant, build_id)
    outdir = args.out_dir / f"{platform}-{variant}"
    shutil.rmtree(outdir, ignore_errors=True)
    outdir.mkdir(parents=True)
    debug = variant != "release"
    record = {"platform": platform, "variant": variant, "build_id": build_id, "expected": EXPECTED[variant],
              "profile_env": {k: env[k] for k in DEBUG_OPT_ENV if k in env},
              "git": git_state(), "sources_sha256": sources_hash(), "host": host_platform.platform(),
              "rustc": version(["rustc", "-V"]), "cargo": version(["cargo", "-V"]), "node": version(["node", "-v"]),
              "tauri_cli": NODE_DEPS["@tauri-apps/cli"], "started": datetime.datetime.now().isoformat(timespec="seconds")}

    if platform == "android":
        gen = build / "src-tauri/gen/android"
        if not gen.exists():
            sys.exit("no Android project: run `cutsweep.py setup --platform android`")
        # The Gradle daemon would keep the environment of an earlier build (CARGO_PROFILE_DEV_*).
        sh([gen / ("gradlew.bat" if os.name == "nt" else "gradlew"), "--stop"], cwd=gen, env=env, check=False)
        apks = gen / "app/build/outputs/apk"
        shutil.rmtree(apks, ignore_errors=True)
        command = ["node", cli, "android", "build", "--ci", "--apk", "--target", "aarch64", "--target", "x86_64"]
        if debug:
            command.append("--debug")
        sh(command, cwd=build, env=env)
        # Exact artifact paths of the universal APK (Tauri CLI 2.13.0, AGP 8).
        produced = apks / ("universal/debug/app-universal-debug.apk" if debug
                           else "universal/release/app-universal-release-unsigned.apk")
        if not produced.exists():
            found = "\n".join(str(p) for p in apks.rglob("*.apk"))
            sys.exit(f"expected {produced}, found:\n{found}")
        artifact = outdir / "cutsweep.apk"
        if debug:
            shutil.copyfile(produced, artifact)
        else:
            sign_release(build, produced, artifact, env)
        record["debuggable"] = android_debuggable(artifact, build_tools(env["ANDROID_HOME"]))
        if record["debuggable"] != ANDROID_DEBUGGABLE[variant]:
            sys.exit(f"{artifact}: debuggable={record['debuggable']}, expected {ANDROID_DEBUGGABLE[variant]}")
    elif platform in DESKTOP:
        if platform != host():
            sys.exit(f"build for {platform} on a {platform} host (this is {host()})")
        command = ["node", cli, "build", "--no-bundle", "--ci"]
        if debug:
            command.append("--debug")
        sh(command, cwd=build, env=env)
        produced = build / "src-tauri/target" / ("debug" if debug else "release") / ("cutsweep" + EXE)
        artifact = outdir / ("cutsweep" + EXE)
        shutil.copy2(produced, artifact)
    elif platform == "ios":
        if host() != "macos":
            sys.exit("iOS builds need macOS with Xcode")
        gen = build / "src-tauri/gen/apple"
        if not gen.exists():
            sys.exit("no Xcode project: run `cutsweep.py setup --platform ios`")
        target = args.ios_target
        command = ["node", cli, "ios", "build", "--ci", "--target", target]
        if target == "aarch64":
            # Device builds are signed with the development team (APPLE_DEVELOPMENT_TEAM) and keep
            # get-task-allow, so the log can be copied from the app container in every variant.
            command += ["--export-method", "debugging"]
        if debug:
            command.append("--debug")
        # The CLI's Xcode Rust build phase filters process environment variables.
        # Cargo still reads project configuration from the generated workspace.
        cargo_config = build / "src-tauri/.cargo/config.toml"
        cargo_config.parent.mkdir(exist_ok=True)
        config = ("[env]\n" + "".join(f'{key} = {{ value = "{env[key]}", force = true }}\n'
                                       for key in ("CUTSWEEP_VARIANT", "CUTSWEEP_BUILD_ID")))
        if variant == "debug-opt":
            config += "\n[profile.dev]\nopt-level = 3\ndebug-assertions = false\noverflow-checks = false\n"
        before = time.time()
        with cargo_config.open("x", encoding="utf-8") as f:
            f.write(config)
        try:
            sh(command, cwd=build, env=env)
        finally:
            cargo_config.unlink()
        pattern = "*.ipa" if target == "aarch64" else "*.app"
        candidates = [p for p in gen.rglob(pattern) if p.stat().st_mtime >= before - 1 and "Intermediates" not in str(p)]
        if not candidates:
            found = "\n".join(str(p) for p in gen.rglob(pattern))
            sys.exit(f"no new {pattern} under {gen}; found:\n{found}")
        produced = max(candidates, key=lambda p: p.stat().st_mtime)
        artifact = outdir / produced.name
        if produced.is_dir():
            shutil.copytree(produced, artifact, symlinks=True)
        else:
            shutil.copyfile(produced, artifact)
        record["ios_target"] = target
    else:
        sys.exit(f"unknown platform {platform}")

    record["command"] = " ".join(str(c) for c in command)
    record["artifact"] = str(artifact.relative_to(outdir))
    record["artifact_sha256"] = sha256(artifact) if artifact.is_file() else tree_hash(artifact)
    record["finished"] = datetime.datetime.now().isoformat(timespec="seconds")
    (outdir / "build.json").write_text(json.dumps(record, indent=2) + "\n")
    say("BUILD_OK", artifact, record["artifact_sha256"][:16], build_id)


def tree_hash(path):
    digest = hashlib.sha256()
    for f in sorted(p for p in path.rglob("*") if p.is_file()):
        digest.update(str(f.relative_to(path)).encode() + b"\0" + f.read_bytes())
    return digest.hexdigest()


# ---------------------------------------------------------------- verification

def parse_log(text):
    records = []
    for line in text.splitlines():
        tag, _, body = line.partition(" ")
        if body.startswith("{"):
            try:
                records.append((tag, json.loads(body)))
            except json.JSONDecodeError:
                records.append(("CORRUPT", {"line": line[:200]}))
    return records


def verify(text, build_record, run_id=None):
    """Returns a list of problems; empty means the run is usable."""
    records = parse_log(text)
    tags = [t for t, _ in records]
    problems = []
    env = next((r for t, r in records if t == "ENV"), None)
    if env is None:
        return ["no ENV line"]
    got = env.get("build", {})
    variant = build_record["variant"]
    if run_id and env.get("run") != run_id:
        problems.append(f"run id {env.get('run')} != {run_id}")
    if got.get("variant") != variant:
        problems.append(f"binary variant {got.get('variant')} != {variant}")
    if got.get("build_id") != build_record["build_id"]:
        problems.append(f"build id {got.get('build_id')} != {build_record['build_id']}")
    cargo = got.get("cargo", {})
    expected = EXPECTED[variant]
    for key in ["profile", "opt_level"]:
        if cargo.get(key) != expected[key]:
            problems.append(f"Cargo {key}={cargo.get(key)} != {expected[key]}")
    if got.get("debug_assertions") != expected["debug_assertions"]:
        problems.append(f"cfg!(debug_assertions)={got.get('debug_assertions')} != {expected['debug_assertions']}")
    if got.get("os") == "android" and env.get("debuggable") not in (None, ANDROID_DEBUGGABLE[variant]):
        problems.append(f"installed app debuggable={env.get('debuggable')} != {ANDROID_DEBUGGABLE[variant]}")
    if "CORRUPT" in tags:
        problems.append("unparseable lines")
    if "FAILED" in tags:
        problems.append("FAILED: " + next(r for t, r in records if t == "FAILED").get("error", "")[:300])
    done = [r for t, r in records if t == "DONE"]
    if not done:
        problems.append("no DONE line")
        return problems
    if run_id and done[-1].get("run") != run_id:
        problems.append("DONE belongs to another run")
    cfg = env.get("cfg", {})
    lat = [r for t, r in records if t == "LAT"]
    if not {"rounds", "shapes", "sizes", "routes", "iters"} <= cfg.keys():
        return problems + ["missing latency configuration"]
    cells = product(range(1, cfg["rounds"] + 1), cfg["shapes"], cfg["sizes"])
    if Counter((r["round"], r["shape"], r["n"]) for r in lat) != Counter(cells):
        problems.append("missing or duplicate latency cells")
    if any(set(r["times"]) != set(cfg["routes"]) or any(len(v) != cfg["iters"] for v in r["times"].values())
           for r in lat):
        problems.append("incomplete per-route latency samples")
    counted = sum(len(v) for r in lat for v in r["times"].values())
    want = cfg.get("rounds", 0) * len(cfg.get("shapes", [])) * len(cfg.get("sizes", [])) * len(cfg.get("routes", [])) * cfg.get("iters", 0)
    if not (counted == done[-1].get("samples") == want):
        problems.append(f"samples: log {counted}, DONE {done[-1].get('samples')}, expected {want}")
    rounds = [r["round"] for t, r in records if t == "ROUND_DONE"]
    if rounds != list(range(1, cfg.get("rounds", 0) + 1)):
        problems.append(f"ROUND_DONE sequence {rounds}")
    # The DONE sample count covers latency only. Check the independent phase records too.
    # The raw-cut study scales the frame sweep and the spaced calls by 1/8 (bench.ts `scaled`).
    scale = 8 if cfg.get("routes") and set(cfg["routes"]) <= RAW_ROUTES else 1
    if cfg.get("ui"):
        ui = [r for t, r in records if t == "UI"]
        want_ui = Counter(product(cfg["shapes"], (n // scale for n in (16384, 65536, 262144, 1048576))))
        if Counter((r["shape"], r["n"]) for r in ui) != want_ui or tags.count("UI_IDLE") != 1:
            problems.append("incomplete UI sweep")
        if any(set(r["rows"]) != set(cfg["routes"]) or any(len(v) != 15 for v in r["rows"].values()) for r in ui):
            problems.append("incomplete per-route UI samples")
    if cfg.get("sparse"):
        spaced = [r for t, r in records if t == "SPARSE"]
        routes = RAW_ROUTES if scale > 1 else {"direct", "fetch"}
        if sorted(r["n"] for r in spaced) != [16384 // scale, 65536 // scale] or any(
            set(r["times"]) != routes or any(len(v) != 6 for v in r["times"].values()) for r in spaced
        ):
            problems.append("incomplete spaced calls")
    if cfg.get("lt"):
        cells = product(range(1, cfg["ltRounds"] + 1), cfg["shapes"], cfg["ltSizes"], cfg["routes"])
        want_lt = {cell: cfg["ltIters"] for cell in cells if cfg["ltIters"] > 0}
        got_lt = Counter((r["round"], r["shape"], r["n"], r["route"])
                         for tag, block in records if tag == "LT" for r in block["rows"])
        if got_lt != want_lt:
            problems.append("incomplete per-call blocking samples")
        idle = [r for t, r in records if t == "LT_IDLE"]
        if len(idle) != 1 or idle[0].get("cssAnimation") != cfg["ltAnim"]:
            problems.append("missing or mismatched LT baseline")
        elif cfg["ltAnim"] and not idle[0].get("animMoving"):
            problems.append("CSS animation did not move")
    if cfg.get("stream"):
        cells = product(range(1, cfg["streamRounds"] + 1), cfg["shapes"], cfg["streamChunks"], cfg["routes"])
        want_stream = {cell: cfg["streamIters"] for cell in cells if cfg["streamIters"] > 0}
        got_stream = Counter((r["round"], r["shape"], r["chunk"], r["route"])
                             for tag, block in records if tag == "STREAM" for r in block["rows"])
        if got_stream != want_stream:
            problems.append("incomplete streaming samples")
        idle = [r for t, r in records if t == "STREAM_IDLE"]
        if len(idle) != 1 or idle[0].get("cssAnimation") != cfg["ltAnim"]:
            problems.append("missing or mismatched STREAM baseline")
        elif cfg["ltAnim"] and not idle[0].get("animMoving"):
            problems.append("CSS animation did not move")
    return problems


def finish(label, outdir, text, header, build_record, run_id):
    outdir.mkdir(parents=True, exist_ok=True)
    problems = verify(text, build_record, run_id)
    header["checks"] = problems or "ok"
    body = "DEVICE " + json.dumps(header, ensure_ascii=False) + "\n" + text
    if problems:
        path = outdir / f"{label}.rejected.log"
        path.write_text(body, encoding="utf-8")
        say("REJECTED", path)
        for p in problems:
            say("  -", p)
        sys.exit(1)
    path = outdir / f"{label}.log"
    path.write_text(body, encoding="utf-8")
    say("RUN_OK", path)


# ---------------------------------------------------------------- run: Android

class Adb:
    def __init__(self, serial):
        sdk = android_env()["ANDROID_HOME"]
        self.bin = str(Path(sdk) / "platform-tools" / ("adb" + EXE))
        self.sdk = sdk
        self.serial = serial

    def __call__(self, *args, timeout=60, check=True):
        result = subprocess.run([self.bin, "-s", self.serial, *args], capture_output=True, text=True,
                                timeout=timeout, encoding="utf-8", errors="replace")
        if check and result.returncode:
            raise RuntimeError(f"adb {' '.join(args)}: {result.stdout}{result.stderr}")
        return result.stdout.replace("\r", "")

    def prop(self, name):
        return self("shell", "getprop", name).strip()


def boot_avd(adb_bin, sdk, avd, port):
    serial = f"emulator-{port}"
    log = open(Path(os.environ.get("TMPDIR", "/tmp")) / f"cutsweep-{avd}.emulator.log", "w")
    proc = subprocess.Popen(
        [str(Path(sdk) / "emulator/emulator"), "@" + avd, "-port", str(port), "-no-window", "-no-boot-anim",
         "-no-audio", "-no-snapshot", "-wipe-data", "-no-metrics", "-gpu", "swiftshader_indirect"],
        stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    deadline = time.monotonic() + 420
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            sys.exit(f"emulator exited: {proc.returncode}")
        booted = subprocess.run([adb_bin, "-s", serial, "shell", "getprop", "sys.boot_completed"],
                                capture_output=True, text=True).stdout.strip()
        if booted == "1":
            time.sleep(20)  # let the system settle after boot
            return serial, proc
        time.sleep(2)
    sys.exit("AVD boot timeout")


def android_device(adb):
    def grep(text, needle):
        return next((l.strip() for l in text.splitlines() if needle in l), None)
    return {
        "serial": adb.serial, "model": adb.prop("ro.product.model"), "sdk": adb.prop("ro.build.version.sdk"),
        "abi": adb.prop("ro.product.cpu.abi"), "fingerprint": adb.prop("ro.build.fingerprint"),
        "webview": grep(adb("shell", "dumpsys", "webviewupdate", check=False), "Current WebView package"),
        "thermal": grep(adb("shell", "dumpsys", "thermalservice", check=False), "Thermal Status"),
        "battery": grep(adb("shell", "dumpsys", "battery", check=False), "temperature"),
    }


def run_android(args, build_record, artifact, extras, header):
    proc = None
    serial = args.serial
    adb = Adb(serial or "")
    try:
        if args.avd:
            serial, proc = boot_avd(adb.bin, adb.sdk, args.avd, args.port)
            adb.serial = serial
        elif not serial:
            sys.exit("--serial or --avd")
        header["device"] = android_device(adb)
        # Debug and release are signed with different keys: always start from a clean install.
        adb("uninstall", PACKAGE, check=False)
        adb("install", "-t", str(artifact), timeout=300)
        flags = adb("shell", "dumpsys", "package", PACKAGE)
        installed_debuggable = bool(re.search(r"(pkgFlags|flags)=\[[^\]]*DEBUGGABLE", flags))
        header["installed_debuggable"] = installed_debuggable
        if installed_debuggable != ANDROID_DEBUGGABLE[build_record["variant"]]:
            sys.exit(f"installed app debuggable={installed_debuggable}, variant {build_record['variant']}")
        adb("shell", "rm", "-f", ANDROID_LOG, check=False)
        if adb("shell", "ls", ANDROID_LOG, check=False).strip() == ANDROID_LOG:
            sys.exit(f"could not delete {ANDROID_LOG}")
        adb("shell", "input", "keyevent", "224", check=False)
        adb("shell", "wm", "dismiss-keyguard", check=False)
        start = ["shell", "am", "start", "-W", "-n", f"{PACKAGE}/.MainActivity"]
        for key, value in extras.items():
            start += ["--es", key, str(value)]
        launched = adb(*start)
        if "Status: ok" not in launched and "Complete" not in launched:
            sys.exit(launched)
        pid = adb("shell", "pidof", PACKAGE, check=False).strip()
        # Observable inspector configuration: the devtools socket exists only with WebView debugging enabled.
        sockets = adb("shell", "cat", "/proc/net/unix", check=False)
        header["devtools_socket"] = (f"webview_devtools_remote_{pid}" in sockets) if pid else None
        header["inspector_attached"] = "not_verified"
        # The system can kill the app (for example when a provider it uses dies), which would otherwise
        # leave the runner waiting for DONE until the timeout.
        text = poll(lambda: adb("shell", "cat", ANDROID_LOG, check=False), args.timeout,
                    alive=lambda: bool(adb("shell", "pidof", PACKAGE, check=False).strip()))
        pulled = Path(args.out) / f".{args.label}.pull"
        adb("pull", ANDROID_LOG, str(pulled), timeout=120)
        text = pulled.read_text(encoding="utf-8")
        pulled.unlink()
        header["after"] = android_device(adb)
        return text
    finally:
        if serial and not args.keep and not args.avd:
            adb("uninstall", PACKAGE, check=False)
        if proc:
            subprocess.run([adb.bin, "-s", serial, "emu", "kill"], capture_output=True)
            try:
                proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)


def poll(read, timeout, alive=lambda: True):
    """Reads the log until DONE/FAILED. Each read returns the whole file (it only grows in batches)."""
    deadline = time.monotonic() + timeout
    last = -1
    text = ""
    while time.monotonic() < deadline:
        time.sleep(5)
        text = read() or ""
        if "No such file" in text or "Permission denied" in text:
            text = ""
        lines = text.count("\n")
        if lines != last:
            tail = text.strip().splitlines()[-1][:140] if text.strip() else ""
            say(f"{lines} lines · {tail}")
            last = lines
        if re.search(r"^(DONE|FAILED) ", text, re.M):
            return text
        if not alive():
            time.sleep(1)
            text = read() or text
            if re.search(r"^(DONE|FAILED) ", text, re.M):
                return text
            sys.exit("the app exited before DONE\n" + text[-2000:])
    sys.exit("benchmark did not finish\n" + text[-2000:])


# ---------------------------------------------------------------- run: desktop

def run_desktop(args, build_record, artifact, extras, header):
    if args.platform != host():
        sys.exit(f"run {args.platform} binaries on a {args.platform} host")
    log = (Path(args.out) / f".{args.label}.part.log").resolve()
    log.unlink(missing_ok=True)
    argv = [str(artifact), f"log={log}", "exit=1"] + [f"{k}={v}" for k, v in extras.items()]
    header["device"] = {"host": host_platform.platform(), "machine": host_platform.machine(),
                        "node": host_platform.node() if args.keep_hostname else None, "cpus": os.cpu_count()}
    header["note"] = "keep the window visible and in front during the run"
    say("$", " ".join(argv))
    proc = subprocess.Popen(argv)
    try:
        text = poll(lambda: log.read_text(encoding="utf-8") if log.exists() else "", args.timeout,
                    alive=lambda: proc.poll() is None)
        try:
            proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            pass
        header["exit_code"] = proc.returncode
        return text
    finally:
        if proc.poll() is None:
            proc.kill()
        log.unlink(missing_ok=True)


# ---------------------------------------------------------------- run: iOS

def run_ios(args, build_record, artifact, extras, header):
    if host() != "macos":
        sys.exit("iOS runs need macOS with Xcode")
    launch_args = [f"{k}={v}" for k, v in extras.items()]
    tmp = (Path(args.out) / f".{args.label}.ios.log").resolve()
    if args.simulator:
        sim = args.simulator
        sh(["xcrun", "simctl", "boot", sim], check=False)
        sh(["xcrun", "simctl", "uninstall", sim, PACKAGE], check=False)
        sh(["xcrun", "simctl", "install", sim, artifact])
        container = Path(out(["xcrun", "simctl", "get_app_container", sim, PACKAGE, "data"]))
        log = container / IOS_LOG
        log.unlink(missing_ok=True)
        header["device"] = {"simulator": sim, "runtime": out(["xcrun", "simctl", "list", "devices", sim])[-400:]}
        sh(["xcrun", "simctl", "launch", "--terminate-running-process", sim, PACKAGE, *launch_args])
        try:
            return poll(lambda: log.read_text(encoding="utf-8") if log.exists() else "", args.timeout)
        finally:
            sh(["xcrun", "simctl", "terminate", sim, PACKAGE], check=False)
    device = args.device
    if not device:
        sys.exit("--device UDID (xcrun devicectl list devices) or --simulator NAME")
    devctl = ["xcrun", "devicectl"]
    details = json.loads(out(devctl + ["device", "info", "details", "--device", device, "--quiet",
                                       "--json-output", "-"]))["result"]
    header["device"] = {"model": details["hardwareProperties"]["marketingName"],
                        "os_version": details["deviceProperties"]["osVersionNumber"]}
    # Install in place to retain device trust between phases.
    # devicectl installs the signed .app inside the exported IPA.
    with tempfile.TemporaryDirectory() as extracted:
        sh(["ditto", "-x", "-k", artifact, extracted])
        apps = list((Path(extracted) / "Payload").glob("*.app"))
        if len(apps) != 1:
            sys.exit(f"expected one app in {artifact}, found {len(apps)}")
        sh(devctl + ["device", "install", "app", "--device", device, apps[0]])

    def read():
        tmp.unlink(missing_ok=True)
        subprocess.run(devctl + ["device", "copy", "from", "--device", device, "--domain-type", "appDataContainer",
                                 "--domain-identifier", PACKAGE, "--source", IOS_LOG, "--destination", str(tmp)],
                       capture_output=True, text=True)
        if not tmp.exists():
            return ""
        content = tmp.read_text(encoding="utf-8")
        first = content.partition("\n")[0]
        if first.startswith("ENV ") and json.loads(first[4:]).get("run") == extras["run"]:
            return content
        return ""

    # Ignore the previous log until the first flush of the new launch.
    sh(devctl + ["device", "process", "launch", "--device", device, "--terminate-existing", PACKAGE, *launch_args])
    try:
        return poll(read, args.timeout)
    finally:
        tmp.unlink(missing_ok=True)
        if not args.keep:
            sh(devctl + ["device", "uninstall", "app", "--device", device, PACKAGE], check=False)


# ---------------------------------------------------------------- run / matrix / check

def load_build(args, variant):
    outdir = args.out_dir / f"{args.platform}-{variant}"
    path = outdir / "build.json"
    if not path.exists():
        sys.exit(f"{path} missing: run `cutsweep.py build --platform {args.platform} --variant {variant}`")
    record = json.loads(path.read_text())
    artifact = outdir / record["artifact"]
    actual = sha256(artifact) if artifact.is_file() else tree_hash(artifact)
    if actual != record["artifact_sha256"]:
        sys.exit(f"{artifact} changed after the build")
    return record, artifact


def run_once(args, variant, label, extras):
    record, artifact = load_build(args, variant)
    run_id = uuid.uuid4().hex[:12]
    extras = {"run": run_id, **extras}
    Path(args.out).mkdir(parents=True, exist_ok=True)
    header = {"label": label, "platform": args.platform, "variant": variant, "run": run_id, "extras": extras,
              "build": record, "started": datetime.datetime.now().isoformat(timespec="seconds")}
    say("RUN", label, variant, run_id)
    runner = {"android": run_android, "ios": run_ios}.get(args.platform, run_desktop)
    saved_label = args.label
    args.label = label
    try:
        text = runner(args, record, artifact, extras, header)
    finally:
        args.label = saved_label
    header["finished"] = datetime.datetime.now().isoformat(timespec="seconds")
    finish(label, Path(args.out), text, header, record, run_id)


def parse_extras(items):
    extras = {}
    for item in items:
        if "=" not in item:
            sys.exit(f"expected key=value, got {item!r}")
        key, value = item.split("=", 1)
        extras[key] = value
    return extras


def cmd_run(args):
    extras = {**PHASES[args.phase], **parse_extras(args.extras)} if args.phase else parse_extras(args.extras)
    run_once(args, args.variant, args.label, extras)


PHASES = {
    # Full Android study: bench.ts defaults to 14 sizes through 1 MiB, then UI and spaced calls.
    "full": {"routes": "direct,parse,fetch,binary", "ui": "1", "sparse": "1"},
    # Latency sweep of the profile study: 8–128 KiB, two shapes, 3 paired rounds.
    "latency": {"sizes": PROFILE_SIZES, "ui": "0", "sparse": "0"},
    # UI blocking at 32/64 KiB (Android: also the Looper monitor), without and with a main-thread animation.
    "lt": {"rounds": "0", "ui": "0", "sparse": "0", "lt": "1", "sizes": "32768,65536", "routes": "direct,fetch"},
    "ltanim": {"rounds": "0", "ui": "0", "sparse": "0", "lt": "1", "ltAnim": "1", "sizes": "32768,65536",
               "routes": "direct,fetch"},
    # Raw-cut study, the `full`, `lt` and `ltanim` phases for `tauri::ipc::Response` bytes: eval (rawdirect, raw
    # cut above n) and fetch (rawfetch, Tauri's 1,024-byte raw cut), pseudo-random bytes (rand) and the bytes of
    # the rows JSON (rows). Frame sweep and spaced calls are scaled by 1/8 in bench.ts.
    "rawfull": {"routes": "rawdirect,rawfetch", "shapes": "rand,rows", "sizes": RAW_SIZES, "ui": "1", "sparse": "1"},
    "rawlt": {"rounds": "0", "ui": "0", "sparse": "0", "lt": "1", "routes": "rawdirect,rawfetch",
              "shapes": "rand,rows", "sizes": RAW_LT_SIZES, "ltSizes": RAW_LT_SIZES},
    "rawltanim": {"rounds": "0", "ui": "0", "sparse": "0", "lt": "1", "ltAnim": "1", "routes": "rawdirect,rawfetch",
                  "shapes": "rand,rows", "sizes": RAW_LT_SIZES, "ltSizes": RAW_LT_SIZES},
    # Raw streaming through a Channel: a 1 MiB file (`rand`) sent as consecutive 4, 8, 16 and 32 KiB messages
    # without waiting, eval (rawdirect) or fetch (rawfetch, Tauri's 1,024-byte cut), CSS animation off and on.
    "rawstream": {"rounds": "0", "ui": "0", "sparse": "0", "stream": "1", "mode": "channel",
                  "routes": "rawdirect,rawfetch", "shapes": "rand", "sizes": RAW_STREAM_CHUNKS,
                  "streamChunks": RAW_STREAM_CHUNKS},
    "rawstreamanim": {"rounds": "0", "ui": "0", "sparse": "0", "stream": "1", "ltAnim": "1", "mode": "channel",
                      "routes": "rawdirect,rawfetch", "shapes": "rand", "sizes": RAW_STREAM_CHUNKS,
                      "streamChunks": RAW_STREAM_CHUNKS},
}


def cmd_matrix(args):
    variants = args.variants.split(",")
    phases = args.phases.split(",")
    for v in variants:
        if v not in VARIANTS:
            sys.exit(f"unknown variant {v}")
    if args.build:
        # Build everything first: compiling while a benchmark runs would skew the timings.
        for v in variants:
            args.variant = v
            cmd_build(args)
    extras = parse_extras(args.extras)
    for v in variants:
        load_build(args, v)
    for repeat in range(1, args.repeat + 1):
        # Rotate the variant order between repetitions so no variant always runs first.
        order = variants[(repeat - 1) % len(variants):] + variants[:(repeat - 1) % len(variants)]
        for v in order:
            for phase in phases:
                suffix = "" if phase == "latency" else f"-{phase}"
                rep = f"-r{repeat}" if args.repeat > 1 else ""
                run_once(args, v, f"{args.label}-{v}{suffix}{rep}", {**PHASES[phase], **extras})


def cmd_check(args):
    bad = 0
    for path in args.logs:
        text = Path(path).read_text(encoding="utf-8")
        first, _, rest = text.partition("\n")
        header = json.loads(first.partition(" ")[2])
        problems = verify(rest, header["build"], header.get("run"))
        print(f"{path}: {'ok' if not problems else '; '.join(problems)}")
        bad += bool(problems)
    sys.exit(1 if bad else 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    def common(p, variant=True):
        p.add_argument("--platform", choices=PLATFORMS, default=host())
        p.add_argument("--build-dir", type=Path, default=Path(os.environ.get("CUTSWEEP_BUILD", HERE / "build")),
                       help="generated project (default: ./build)")
        p.add_argument("--out-dir", type=Path, default=None, help="built artifacts (default: <build-dir>/out)")
        p.add_argument("--ios-target", default="aarch64", choices=["aarch64", "aarch64-sim", "x86_64"],
                       help="iOS: aarch64 = device (default); *-sim / x86_64 = simulator")
        if variant:
            p.add_argument("--variant", choices=VARIANTS, required=True)

    def target(p):
        p.add_argument("--label", required=True, help="log name prefix, e.g. realme, win11-laptop, iphone12")
        p.add_argument("--out", default=str(HERE.parent / "raw-profiles"), help="log directory")
        p.add_argument("--serial", help="Android device serial")
        p.add_argument("--avd", help="Android: boot this AVD from a wiped state")
        p.add_argument("--port", type=int, default=5580)
        p.add_argument("--device", help="iOS device UDID")
        p.add_argument("--simulator", help="iOS simulator name or UDID")
        p.add_argument("--timeout", type=int, default=7200)
        p.add_argument("--keep", action="store_true", help="leave the app installed")
        p.add_argument("--keep-hostname", action="store_true", help="record the desktop host name")
        p.add_argument("extras", nargs="*", help="key=value passed to the benchmark (see bench.ts readConfig)")

    p = sub.add_parser("setup", help="create the Tauri project and the patched tauri crate")
    common(p, variant=False)
    p.set_defaults(func=cmd_setup)
    p = sub.add_parser("build", help="build one variant")
    common(p)
    p.set_defaults(func=cmd_build)
    p = sub.add_parser("run", help="run one variant once")
    common(p)
    target(p)
    p.add_argument("--phase", choices=sorted(PHASES), help="start from the settings of a matrix phase (see PHASES)")
    p.set_defaults(func=cmd_run)
    p = sub.add_parser("matrix", help="run several variants and phases")
    common(p, variant=False)
    target(p)
    p.add_argument("--variants", default=",".join(VARIANTS))
    p.add_argument("--phases", default="latency", help="comma list of: " + ", ".join(PHASES))
    p.add_argument("--repeat", type=int, default=1)
    p.add_argument("--build", action="store_true", help="build the variants first")
    p.set_defaults(func=cmd_matrix)
    p = sub.add_parser("check", help="re-check saved logs")
    p.add_argument("logs", nargs="+")
    p.set_defaults(func=cmd_check)

    args = parser.parse_args()
    if getattr(args, "build_dir", None):
        args.build_dir = args.build_dir.resolve()
        args.out_dir = (args.out_dir or args.build_dir / "out").resolve()
    args.func(args)


if __name__ == "__main__":
    main()
