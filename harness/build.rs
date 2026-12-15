// App commands need explicit permissions: on WebView 61 (API 27) Wry reports the origin as
// about:blank, and Tauri applies the ACL to commands from remote origins.
//
// The Cargo profile actually used is exported to the app, which reports it in the log header, so the
// runner can reject a binary whose profile differs from the requested variant.
fn main() {
    for (exported, cargo) in [
        ("CUTSWEEP_PROFILE", "PROFILE"),
        ("CUTSWEEP_OPT_LEVEL", "OPT_LEVEL"),
        ("CUTSWEEP_DEBUG", "DEBUG"),
    ] {
        println!("cargo:rustc-env={exported}={}", std::env::var(cargo).unwrap_or_default());
    }
    // Set by cutsweep.py for every build; a new id also forces this script (and the profile capture) to rerun.
    for name in ["CUTSWEEP_VARIANT", "CUTSWEEP_BUILD_ID"] {
        println!("cargo:rerun-if-env-changed={name}");
        println!("cargo:rustc-env={name}={}", std::env::var(name).unwrap_or_else(|_| "unknown".into()));
    }
    tauri_build::try_build(tauri_build::Attributes::new().app_manifest(
        tauri_build::AppManifest::new().commands(&[
            "set_cut",
            "set_raw_cut",
            "set_parse",
            "payload",
            "payload_raw",
            "payload_channel",
            "payload_channel_raw",
            "stream_raw",
            "bench_config",
            "bench_log",
            "bench_exit",
        ]),
    ))
    .expect("tauri build");
}
