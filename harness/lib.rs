// Benchmark of Tauri's JSON direct-delivery cut on Android.
//
// Every route delivers the same JSON text, with an exact serialized size:
//   direct -> `payload` with the cut above n (eval of the JSON as a JS literal)
//   parse  -> like direct, but the eval uses JSON.parse('...') (Tauri's format_raw)
//   fetch  -> `payload` with the default 8,192-byte cut (channel fetch)
//   binary -> `payload_raw`, the same bytes as a `tauri::ipc::Response` (channel fetch)
use std::collections::HashMap;
use std::sync::Mutex;

use serde_json::value::RawValue;
use tauri::ipc::Response;

const MAX_BYTES: usize = 1 << 20;
const SEED_LEN: usize = 8;
static TEMPLATES: Mutex<Option<HashMap<(bool, usize), (Vec<u8>, usize)>>> = Mutex::new(None);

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

fn bytes_for(shape: &str, n: usize, seed: u32) -> Result<Vec<u8>, String> {
    if n < 64 || n > MAX_BYTES {
        return Err(format!("tamanho fora da faixa: {n}"));
    }
    let rows = match shape {
        "rows" => true,
        "str" => false,
        _ => return Err(format!("formato desconhecido: {shape}")),
    };
    let mut guard = TEMPLATES.lock().unwrap();
    let cache = guard.get_or_insert_with(HashMap::new);
    if !cache.contains_key(&(rows, n)) {
        cache.insert((rows, n), build(rows, n)?);
    }
    let (template, at) = &cache[&(rows, n)];
    let mut bytes = template.clone();
    bytes[*at..*at + SEED_LEN].copy_from_slice(format!("{seed:08x}").as_bytes());
    Ok(bytes)
}

#[tauri::command]
fn set_cut(n: usize) {
    tauri::ipc::set_json_direct_execute_threshold(n);
}

/// `parse` route: direct delivery through `format_raw`, which uses JSON.parse('...') for objects > 10 KiB.
#[tauri::command]
fn set_parse(on: bool) {
    tauri::ipc::set_json_direct_parse(on);
}

#[tauri::command]
fn payload(shape: String, n: usize, seed: u32) -> Result<Box<RawValue>, String> {
    let bytes = bytes_for(&shape, n, seed)?;
    // The text is already valid JSON. RawValue keeps the exact size in the invoke response.
    RawValue::from_string(String::from_utf8(bytes).map_err(|e| e.to_string())?)
        .map_err(|e| e.to_string())
}

#[tauri::command]
fn payload_raw(shape: String, n: usize, seed: u32) -> Result<Response, String> {
    Ok(Response::new(bytes_for(&shape, n, seed)?))
}

#[tauri::mobile_entry_point]
pub fn run() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![
            set_cut,
            set_parse,
            payload,
            payload_raw
        ])
        .run(tauri::generate_context!())
        .expect("start cutsweep");
}
