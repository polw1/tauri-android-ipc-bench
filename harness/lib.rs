// Benchmark of Tauri's JSON direct-delivery cut.
//
// Every route delivers the same JSON text, with an exact serialized size.
// mode=invoke (the command response; only Android sends it through the cut):
//   direct -> `payload` with the cut above n (eval of the JSON as a JS literal)
//   parse  -> like direct, but the eval uses JSON.parse('...') (Tauri's format_raw)
//   fetch  -> `payload` with the default 8,192-byte cut (channel fetch)
//   binary -> `payload_raw`, the same bytes as a `tauri::ipc::Response` (channel fetch)
// mode=channel (`tauri::ipc::Channel::send`, which applies the cut on every platform):
//   direct -> `payload_channel` with the cut above n (eval)
//   parse  -> the same channel envelope, formatting the message via Tauri's JSON.parse helper
//   fetch  -> `payload_channel` with the default cut (channel fetch)
//   binary -> `payload_channel_raw` (channel fetch from 1,024 bytes)
// Raw-cut study (MAX_RAW_DIRECT_EXECUTE_THRESHOLD), in either mode, on `payload_raw` / `payload_channel_raw`:
//   rawdirect -> raw cut above n (eval of `new Uint8Array([...]).buffer`)
//   rawfetch  -> raw cut 0 (channel fetch of the bytes at every size)
use std::collections::{BTreeMap, HashMap};
use std::io::Write;
use std::path::PathBuf;
use std::sync::Mutex;

use serde_json::{json, value::RawValue, Value};
use tauri::ipc::{Channel, Response};
use tauri::{AppHandle, Manager, Webview};

const MAX_BYTES: usize = 1 << 20;
const SEED_LEN: usize = 8;
static TEMPLATES: Mutex<Option<HashMap<(&'static str, usize), (Vec<u8>, usize)>>> = Mutex::new(None);
// Fixed xorshift32 state of the `rand` shape; bench.ts generates the same bytes to check every response.
const RAND_STATE: u32 = 0x9E37_79B9;

/// Builds JSON with an exact size. `rows` simulates records with numbers, booleans and accented text.
/// Returns the bytes and the position of the 8-hex-digit `s` field.
fn build(rows: bool, n: usize) -> Result<(Vec<u8>, usize), String> {
    let head = format!("{{\"s\":\"{}\",", "0".repeat(SEED_LEN));
    let mut text = head.clone();
    if rows {
        text.push_str("\"rows\":[");
        let mut i = 0usize;
        loop {
            let row = format!(
                "{}{{\"id\":{i},\"nome\":\"ação-{i:05}\",\"valor\":{}.{:02},\"ativo\":{}}}",
                if i == 0 { "" } else { "," },
                i * 7 % 1000,
                i % 100,
                i % 3 == 0
            );
            // leave room to close the array and the padding field
            if text.len() + row.len() + "],\"pad\":\"\"}".len() > n {
                break;
            }
            text.push_str(&row);
            i += 1;
        }
        text.push_str("],\"pad\":\"");
    } else {
        text.push_str("\"p\":\"");
    }
    let close = "\"}";
    if text.len() + close.len() > n {
        return Err(format!("tamanho pequeno demais: {n}"));
    }
    let fill = n - text.len() - close.len();
    text.extend(std::iter::repeat('x').take(fill));
    text.push_str(close);
    if text.len() != n {
        return Err(format!("tamanho {} != {n}", text.len()));
    }
    serde_json::from_str::<serde_json::Value>(&text).map_err(|e| e.to_string())?;
    Ok((text.into_bytes(), head.len() - SEED_LEN - 2))
}

/// `rand` shape, for raw responses only: the 8 seed digits, then pseudo-random bytes (xorshift32), like
/// compressed or media data. It is not JSON.
fn build_rand(n: usize) -> (Vec<u8>, usize) {
    let mut bytes = vec![b'0'; SEED_LEN];
    let mut x = RAND_STATE;
    while bytes.len() < n {
        x ^= x << 13;
        x ^= x >> 17;
        x ^= x << 5;
        bytes.push(x as u8);
    }
    (bytes, 0)
}

fn bytes_for(shape: &str, n: usize, seed: u32) -> Result<Vec<u8>, String> {
    if n < 64 || n > MAX_BYTES {
        return Err(format!("tamanho fora da faixa: {n}"));
    }
    let kind = match shape {
        "rows" => "rows",
        "str" => "str",
        "rand" => "rand",
        _ => return Err(format!("formato desconhecido: {shape}")),
    };
    let mut guard = TEMPLATES.lock().unwrap();
    let cache = guard.get_or_insert_with(HashMap::new);
    if !cache.contains_key(&(kind, n)) {
        let template = if kind == "rand" { build_rand(n) } else { build(kind == "rows", n)? };
        cache.insert((kind, n), template);
    }
    let (template, at) = &cache[&(kind, n)];
    let mut bytes = template.clone();
    bytes[*at..*at + SEED_LEN].copy_from_slice(format!("{seed:08x}").as_bytes());
    Ok(bytes)
}

fn raw_json(shape: &str, n: usize, seed: u32) -> Result<Box<RawValue>, String> {
    if shape == "rand" {
        return Err("rand is a raw-only shape".into());
    }
    let bytes = bytes_for(shape, n, seed)?;
    // The text is already valid JSON. RawValue keeps the exact size in the response.
    RawValue::from_string(String::from_utf8(bytes).map_err(|e| e.to_string())?).map_err(|e| e.to_string())
}

#[tauri::command]
fn set_cut(n: usize) {
    tauri::ipc::set_json_direct_execute_threshold(n);
}

/// Raw-cut study: sets the byte size from which raw responses (`tauri::ipc::Response`) go through the fetch.
#[tauri::command]
fn set_raw_cut(n: usize) {
    tauri::ipc::set_raw_direct_execute_threshold(n);
}

/// `parse` route: direct delivery through `format_raw`, which uses JSON.parse('...') for objects > 10 KiB.
#[tauri::command]
fn set_parse(on: bool) {
    tauri::ipc::set_json_direct_parse(on);
}

#[tauri::command]
fn payload(shape: String, n: usize, seed: u32) -> Result<Box<RawValue>, String> {
    raw_json(&shape, n, seed)
}

#[tauri::command]
fn payload_raw(shape: String, n: usize, seed: u32) -> Result<Response, String> {
    Ok(Response::new(bytes_for(&shape, n, seed)?))
}

#[tauri::command]
fn payload_channel(shape: String, n: usize, seed: u32, channel: Channel<Box<RawValue>>) -> Result<(), String> {
    channel.send(raw_json(&shape, n, seed)?).map_err(|e| e.to_string())
}

#[tauri::command]
fn payload_channel_raw(shape: String, n: usize, seed: u32, channel: Channel<Response>) -> Result<(), String> {
    channel.send(Response::new(bytes_for(&shape, n, seed)?)).map_err(|e| e.to_string())
}

/// Streaming: one `total`-byte payload sent as consecutive `chunk`-byte Channel messages, without waiting for
/// the WebView, like the file read in blocks of Tauri's Channel example. Each message is a separate raw send,
/// so the raw cut applies to the chunk size. Async, as streaming commands are, so it runs off the main thread.
#[tauri::command]
async fn stream_raw(shape: String, total: usize, chunk: usize, seed: u32, channel: Channel<Response>) -> Result<(), String> {
    if chunk == 0 {
        return Err("chunk 0".into());
    }
    let bytes = bytes_for(&shape, total, seed)?;
    for part in bytes.chunks(chunk) {
        channel.send(Response::new(part.to_vec())).map_err(|e| e.to_string())?;
    }
    Ok(())
}

/// Launch configuration: `key=value` process arguments (desktop, iOS). Android passes intent extras
/// through the `CutBench` JavaScript interface instead.
struct Bench {
    args: BTreeMap<String, String>,
    log: Mutex<Option<PathBuf>>,
    checkpoint: Mutex<Option<Value>>,
}

fn log_path(app: &AppHandle, bench: &Bench) -> Result<PathBuf, String> {
    let mut guard = bench.log.lock().unwrap();
    if let Some(path) = guard.as_ref() {
        return Ok(path.clone());
    }
    let path = match bench.args.get("log") {
        Some(path) => PathBuf::from(path),
        // Android: getExternalFilesDir(DIRECTORY_DOCUMENTS), readable with `adb pull` in release builds.
        // iOS: the app's Documents container. Desktop: the user's Documents folder.
        None => app.path().document_dir().map_err(|e| e.to_string())?.join("cutsweep").join("cutsweep.log"),
    };
    *guard = Some(path.clone());
    Ok(path)
}

#[cfg(not(target_os = "android"))]
fn webview_version() -> Value {
    tauri::webview_version().map(Value::String).unwrap_or(Value::Null)
}

// On Android, wry's webview_version() blocks on the activity; the Kotlin bridge reports the package instead.
#[cfg(target_os = "android")]
fn webview_version() -> Value {
    Value::Null
}

/// Observable devtools state. Tauri compiles the devtools API in with `debug_assertions` or its `devtools`
/// feature, which this app does not enable; without `debug_assertions` the inspector is compiled out.
#[allow(unused_variables)]
fn devtools(webview: &Webview) -> Value {
    #[cfg(debug_assertions)]
    {
        if cfg!(any(target_os = "android", target_os = "ios")) {
            // wry returns a constant `false` on mobile, so the inspector state cannot be observed here.
            json!({"compiled": true, "open": "not_verified"})
        } else {
            json!({"compiled": true, "open": webview.is_devtools_open()})
        }
    }
    #[cfg(not(debug_assertions))]
    {
        json!({"compiled": false, "open": "compiled_out"})
    }
}

/// Build profile and environment, recorded in the log header and checked by the runner.
#[tauri::command]
async fn bench_config(app: AppHandle, webview: Webview, bench: tauri::State<'_, Bench>) -> Result<Value, String> {
    let log = log_path(&app, &bench)?;
    Ok(json!({
        "args": bench.args,
        "checkpoint": *bench.checkpoint.lock().unwrap(),
        "os": std::env::consts::OS,
        "arch": std::env::consts::ARCH,
        "variant": env!("CUTSWEEP_VARIANT"),
        "build_id": env!("CUTSWEEP_BUILD_ID"),
        "cargo": {
            "profile": env!("CUTSWEEP_PROFILE"),
            "opt_level": env!("CUTSWEEP_OPT_LEVEL"),
            "debug": env!("CUTSWEEP_DEBUG"),
        },
        "debug_assertions": cfg!(debug_assertions),
        "devtools": devtools(&webview),
        "tauri": tauri::VERSION,
        "webview_version": webview_version(),
        "log": log.to_string_lossy(),
    }))
}

/// Appends a batch of log lines. `start` truncates the file (first batch of a run).
#[tauri::command]
async fn bench_log(app: AppHandle, bench: tauri::State<'_, Bench>, lines: String, start: bool, checkpoint: Option<Value>) -> Result<(), String> {
    let path = log_path(&app, &bench)?;
    if let Some(dir) = path.parent() {
        std::fs::create_dir_all(dir).map_err(|e| format!("{}: {e}", dir.display()))?;
    }
    let mut file = std::fs::OpenOptions::new()
        .create(true)
        .write(true)
        .append(!start)
        .truncate(start)
        .open(&path)
        .map_err(|e| format!("{}: {e}", path.display()))?;
    file.write_all(lines.as_bytes()).map_err(|e| e.to_string())?;
    file.sync_all().map_err(|e| e.to_string())?;
    *bench.checkpoint.lock().unwrap() = checkpoint;
    Ok(())
}

/// Desktop runs end the process when the benchmark finishes (`exit=1`).
#[tauri::command]
fn bench_exit(app: AppHandle, code: i32) {
    app.exit(code);
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    let args = std::env::args()
        .skip(1)
        .filter_map(|arg| arg.split_once('=').map(|(k, v)| (k.to_string(), v.to_string())))
        .collect();
    tauri::Builder::default()
        .manage(Bench { args, log: Mutex::new(None), checkpoint: Mutex::new(None) })
        .invoke_handler(tauri::generate_handler![
            set_cut,
            set_raw_cut,
            set_parse,
            payload,
            payload_raw,
            payload_channel,
            payload_channel_raw,
            stream_raw,
            bench_config,
            bench_log,
            bench_exit
        ])
        .run(tauri::generate_context!())
        .expect("start cutsweep");
}
