// App commands need explicit permissions: on WebView 61 (API 27) Wry reports the origin as
// about:blank, and Tauri applies the ACL to commands from remote origins.
fn main() {
    tauri_build::try_build(tauri_build::Attributes::new().app_manifest(
        tauri_build::AppManifest::new().commands(&["set_cut", "set_parse", "payload", "payload_raw"]),
    ))
    .expect("tauri build");
}
