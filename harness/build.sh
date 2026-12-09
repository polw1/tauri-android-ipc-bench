#!/bin/bash
# Builds the universal benchmark APK (arm64-v8a + x86_64).
# Usage: TAURI_CLI=... build.sh   (after setup.sh)
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$HERE
B=${BUILD:-$HERE/build}
CLI=${TAURI_CLI:?set TAURI_CLI to the tauri.js of @tauri-apps/cli 2.13.0}
ESBUILD=${ESBUILD:-esbuild}
export ANDROID_HOME=${ANDROID_HOME:?} NDK_HOME=${NDK_HOME:?} JAVA_HOME=${JAVA_HOME:?}
export PATH="$JAVA_HOME/bin:$PATH" CARGO_NET_OFFLINE=${CARGO_NET_OFFLINE:-false} CARGO_TERM_COLOR=never

cp "$SRC/Cargo.toml" "$B/src-tauri/Cargo.toml"
cp "$SRC/lib.rs" "$B/src-tauri/src/lib.rs"
cp "$SRC/tauri.conf.json" "$B/src-tauri/tauri.conf.json"
cp "$SRC/capabilities.json" "$B/src-tauri/capabilities/main.json"
cp "$SRC/build.rs" "$B/src-tauri/build.rs"
cp "$SRC/MainActivity.kt" "$B/src-tauri/gen/android/app/src/main/java/com/pdc/cutsweep/MainActivity.kt"
sed -i 's/minSdk = 24/minSdk = 26/' "$B/src-tauri/gen/android/app/build.gradle.kts"

cp "$SRC/bench.ts" "$B/web/bench.ts"
"$ESBUILD" "$B/web/bench.ts" --bundle --format=iife --target=chrome61 --log-level=warning --outfile="$B/dist/bench.js"
cat > "$B/dist/index.html" <<'EOF'
<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>CutSweep</title>
<p id="status">iniciando</p>
<script src="bench.js"></script>
EOF

cd "$B"
# The Gradle Rust plugin calls `tauri` from PATH.
mkdir -p bin && ln -sf "$CLI" bin/tauri
export PATH="$B/bin:$PATH"
cargo tree --manifest-path src-tauri/Cargo.toml --locked --target aarch64-linux-android -e normal -i tauri --depth 1
cargo tree --manifest-path src-tauri/Cargo.toml --locked --target aarch64-linux-android -e normal -i wry --depth 0
node "$CLI" android build --ci --debug --apk --target aarch64 --target x86_64 > build.log 2>&1 || {
  grep -E -A12 'What went wrong:|^error|FAILURE:|failed to' build.log | tail -60
  exit 1
}
apk=$(find src-tauri/gen/android/app/build/outputs/apk -name '*.apk' | head -1)
OUT=${OUT:-$B/cutsweep.apk}
cp "$apk" "$OUT"
sha256sum "$OUT"
unzip -l "$OUT" | grep -E 'lib/.*cutsweep'
