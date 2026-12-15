// Sweep of Tauri's IPC direct-delivery cut (Android, Windows, macOS, iOS, Linux).
// Bundled with esbuild (target chrome61; WebKitGTK, WKWebView and WebView2 support the same syntax).

interface AndroidBridge {
  config(): string; uiMonitor(on: boolean): void; uiReset(): void; uiMaxUs(): number;
}

declare global {
  interface Window {
    // Android only (MainActivity.kt): intent extras and the main Looper monitor.
    CutBench?: AndroidBridge;
    __TAURI_INTERNALS__: {
      invoke(cmd: string, args?: unknown): Promise<any>;
      transformCallback(callback: (data: any) => void, once?: boolean): number;
      unregisterCallback(id: number): void;
    };
  }
}

// rawdirect / rawfetch: the raw-cut study (MAX_RAW_DIRECT_EXECUTE_THRESHOLD). Both return the bytes of a
// `tauri::ipc::Response`; the timer stops at the delivered ArrayBuffer, which is checked afterwards.
type Route = 'direct' | 'parse' | 'fetch' | 'binary' | 'rawdirect' | 'rawfetch';
// rand: pseudo-random bytes, only for the raw routes (it is not JSON).
type Shape = 'str' | 'rows' | 'rand';
// invoke: the command response, which only Android delivers through the cut.
// channel: tauri::ipc::Channel::send, which applies the cut on every platform.
type Mode = 'invoke' | 'channel';

const DEFAULT_CUT = 8192;
const RAW_CUT = 1024;
const HIGH_CUT = 1 << 22;
const isRaw = (route: Route) => route === 'rawdirect' || route === 'rawfetch';
// Large-message frame sweep and spaced calls of the JSON study. The raw-cut study (every route raw) scales
// them by RAW_CUT / DEFAULT_CUT (1/8), so each test sits at the same multiple of the current cut:
// frames at 2, 8, 32 and 128 KiB, spaced calls at 2 and 8 KiB.
const UI_SIZES = [16384, 65536, 262144, 1048576];
const SPARSE_SIZES = [16384, 65536];
const rawStudy = () => cfg.routes.every(isRaw);
const scaled = (sizes: number[]) => rawStudy() ? sizes.map(n => n * RAW_CUT / DEFAULT_CUT) : sizes;
const status = document.querySelector('#status')!;
const decoder = new TextDecoder();
const wait = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));
const frame = () => new Promise<number>(resolve => requestAnimationFrame(resolve));

function fail(message: string): never {
  throw new Error(message);
}

async function bridge() {
  for (let i = 0; i < 100; i++) {
    if (window.__TAURI_INTERNALS__) return;
    await wait(50);
  }
  if (!sessionStorage.getItem('reloaded')) {
    sessionStorage.setItem('reloaded', '1');
    location.reload();
  }
  fail('bridge missing');
}

// Wry reports the origin through the WebViewClient's `currentUrl`, which starts as about:blank and only
// changes in onPageStarted. On WebView 61 the script runs before that, and the ACL rejects the command as remote.
async function ipcReady() {
  if (document.readyState !== 'complete') await new Promise(resolve => addEventListener('load', resolve));
  for (let i = 0; ; i++) {
    try {
      await window.__TAURI_INTERNALS__.invoke('set_cut', {n: DEFAULT_CUT});
      return i;
    } catch (error) {
      if (i >= 40 || !String(error).includes('not allowed')) throw error;
      await wait(250);
    }
  }
}

// Without the Android bridge the Looper columns are -1.
const noBridge: AndroidBridge = {config: () => '{}', uiMonitor() {}, uiReset() {}, uiMaxUs: () => -1};
let B: AndroidBridge = noBridge;
let build: Record<string, any>;
let env: Record<string, any>;
let cfg: ReturnType<typeof readConfig>;
const list = (key: string, fallback: string) => String(env[key] ?? fallback).split(',').filter(Boolean);
const readConfig = () => {
  const android = build.os === 'android';
  const resolution = timerResolution();
  const mode = String(env.mode ?? (android ? 'invoke' : 'channel')) as Mode;
  return {
    mode,
    sizes: list('sizes', '8192,12288,16384,24576,32768,49152,65536,98304,131072,196608,262144,393216,524288,1048576').map(Number),
    shapes: list('shapes', 'str,rows') as Shape[],
    routes: list('routes', mode === 'invoke' ? 'direct,parse,fetch,binary' : 'direct,fetch,binary') as Route[],
    rounds: Number(env.rounds ?? 3),
    iters: Number(env.iters ?? 40),
    warm: Number(env.warm ?? 5),
    ui: env.ui ? env.ui !== '0' : android,
    sparse: env.sparse ? env.sparse !== '0' : android,
    lt: env.lt === '1',
    ltSizes: list('ltSizes', '32768,65536').map(Number),
    ltRounds: Number(env.ltRounds ?? 3),
    ltIters: Number(env.ltIters ?? 20),
    ltAnim: env.ltAnim === '1',
    stream: env.stream === '1',
    streamTotal: Number(env.streamTotal ?? 1048576),
    streamChunks: list('streamChunks', '4096,8192,16384,32768').map(Number),
    streamRounds: Number(env.streamRounds ?? 3),
    streamIters: Number(env.streamIters ?? 5),
    exit: env.exit === '1',
    timerMs: resolution,
    batch: Number(env.batch ?? (resolution > 0.5 ? 10 : 1)),
  };
};
const invoke = (cmd: string, args?: unknown) => window.__TAURI_INTERNALS__.invoke(cmd, args);

// Log lines are buffered and written by `bench_log` between measurements (after each round), never
// inside a timed interval. The first batch truncates the file.
let pending: string[] = [];
let started = false;
// On iOS the native process outlives WKWebView renderer restarts. Commit only
// complete cells, including their seed and sample counts, with their log lines.
let blocks = 0;
let committed = 0;
let finished = false;
function skipCommittedBlock() {
  return ++blocks <= committed;
}
const log = (tag: string, data: unknown) => { pending.push(tag + ' ' + JSON.stringify(data)); };
async function flush() {
  if (!pending.length) return;
  const lines = pending.join('\n') + '\n';
  pending = [];
  const checkpoint = build?.os === 'ios' ? {blocks, seed, samples, finished} : undefined;
  await invoke('bench_log', {lines, start: !started, checkpoint});
  started = true;
}

let fetches = 0;
const originalFetch = window.fetch;
window.fetch = function (input: RequestInfo | URL, init?: RequestInit) {
  const url = typeof input === 'string' ? input : input instanceof URL ? input.href : input.url;
  if (url.includes('__TAURI_CHANNEL__')) fetches++;
  return originalFetch.call(this, input, init);
};

let cut = DEFAULT_CUT;
let rawCut = RAW_CUT;
let parse = false;
async function setCut(value: number) {
  if (cut !== value) {
    await invoke('set_cut', {n: value});
    cut = value;
  }
}

async function setRawCut(value: number) {
  if (rawCut !== value) {
    await invoke('set_raw_cut', {n: value});
    rawCut = value;
  }
}

// Sets the cuts and the eval mode for the route, outside the timed interval. `rawdirect` raises the raw cut
// above every size; `rawfetch` and the other routes keep Tauri's default raw cut, as `fetch` keeps the
// default JSON cut.
async function prepare(route: Route) {
  const direct = route === 'direct' || route === 'parse';
  await setCut(direct ? HIGH_CUT : DEFAULT_CUT);
  await setRawCut(route === 'rawdirect' ? HIGH_CUT : RAW_CUT);
  if (parse !== (route === 'parse')) {
    await invoke('set_parse', {on: route === 'parse'});
    parse = route === 'parse';
  }
}

// The command's own response (null) arrives separately from the channel message. The timer stops at the
// message; `settle()` waits for the response outside the timed interval, so calls never overlap.
let inFlight: Promise<unknown> = Promise.resolve();
const settle = () => inFlight;

function channelCall(cmd: string, args: Record<string, unknown>): Promise<any> {
  const T = window.__TAURI_INTERNALS__;
  return new Promise((resolve, reject) => {
    let message = false;
    let end = false;
    // Rust sends the message, then `{end: true}` when the Channel is dropped. On the fetch path the
    // message can arrive after the end marker, so the callback is removed only after both.
    const id = T.transformCallback((data: any) => {
      if (data && data.end) {
        end = true;
      } else {
        message = true;
        resolve(data.message);
      }
      if (message && end) T.unregisterCallback(id);
    });
    inFlight = T.invoke(cmd, {...args, channel: '__CHANNEL__:' + id}).then(() => undefined, error => {
      T.unregisterCallback(id);
      reject(error);
    });
  });
}

async function call(route: Route, shape: Shape, n: number, seed: number) {
  const binary = route === 'binary' || isRaw(route);
  let value: any;
  if (cfg.mode === 'channel') {
    value = await channelCall(binary ? 'payload_channel_raw' : 'payload_channel', {shape, n, seed});
  } else {
    value = await invoke(binary ? 'payload_raw' : 'payload', {shape, n, seed});
  }
  if (!binary) return value;
  if (!(value instanceof ArrayBuffer)) fail(`${route}: not an ArrayBuffer`);
  if (isRaw(route)) return value;
  return JSON.parse(decoder.decode(value));
}

// The bytes of the `rand` shape after the 8 seed digits: the same xorshift32 stream as lib.rs.
const randTemplates: Record<number, Uint8Array> = {};
function randBytes(n: number) {
  let bytes = randTemplates[n];
  if (!bytes) {
    bytes = new Uint8Array(n);
    let x = 0x9E3779B9;
    for (let i = 8; i < n; i++) {
      x = (x ^ (x << 13)) >>> 0;
      x = (x ^ (x >>> 17)) >>> 0;
      x = (x ^ (x << 5)) >>> 0;
      bytes[i] = x & 255;
    }
    randTemplates[n] = bytes;
  }
  return bytes;
}

function check(value: any, shape: Shape, n: number, seed: number) {
  // Raw routes: every byte, outside the timed interval.
  if (value instanceof ArrayBuffer) {
    if (value.byteLength !== n) fail(`bytes ${shape}/${n}: ${value.byteLength}`);
    if (shape !== 'rand') return check(JSON.parse(decoder.decode(value)), shape, n, seed);
    const got = new Uint8Array(value);
    const hex = seed.toString(16).padStart(8, '0');
    for (let i = 0; i < 8; i++) if (got[i] !== hex.charCodeAt(i)) fail(`seed rand/${n}`);
    const want = randBytes(n);
    for (let i = 8; i < n; i++) if (got[i] !== want[i]) fail(`byte ${i} rand/${n}`);
    return;
  }
  if (!value || value.s !== seed.toString(16).padStart(8, '0')) fail(`seed ${shape}/${n}`);
  if (shape === 'str') {
    if (typeof value.p !== 'string' || value.p.length !== n - 23) fail(`body str/${n}`);
    return;
  }
  const rows = value.rows;
  if (!Array.isArray(rows) || !rows.length || typeof value.pad !== 'string') fail(`body rows/${n}`);
  for (let i = 0; i < rows.length; i++) {
    const row = rows[i];
    if (row.id !== i || row.nome !== 'ação-' + String(i).padStart(5, '0') || row.ativo !== (i % 3 === 0) ||
        Math.abs(row.valor - ((i * 7 % 1000) + (i % 100) / 100)) > 1e-9) fail(`row ${i} rows/${n}`);
  }
}

let seed = 1;
let samples = 0;
// batch=1: one call, the timer stops at the delivered object. batch=K (WebKit, whose performance.now() has
// 1 ms resolution): K complete sequential calls, each waiting for its command response, and the mean per call.
async function timed(route: Route, shape: Shape, n: number, batch = 1) {
  await prepare(route);
  const seeds: number[] = [];
  const values: any[] = [];
  for (let k = 0; k < batch; k++) seeds.push(seed++);
  const start = performance.now();
  if (batch === 1) {
    values.push(await call(route, shape, n, seeds[0]));
  } else {
    for (const s of seeds) {
      values.push(await call(route, shape, n, s));
      await settle();
    }
  }
  const ms = (performance.now() - start) / batch;
  await settle();
  for (let k = 0; k < batch; k++) check(values[k], shape, n, seeds[k]);
  return ms;
}

// Smallest observable step of performance.now(): ~0.1 ms in Chromium, 1 ms in WebKit.
function timerResolution() {
  let min = Infinity;
  for (let i = 0; i < 20; i++) {
    const a = performance.now();
    let b = a;
    while (b === a) b = performance.now();
    min = Math.min(min, b - a);
  }
  return round3(min);
}

// WebView 61 (API 27) has neither Object.fromEntries nor Array.prototype.flatMap.
function byRoute<T>(): Record<string, T[]> {
  const out: Record<string, T[]> = {};
  for (const route of cfg.routes) out[route] = [];
  return out;
}

function rotate<T>(items: T[], by: number) {
  const k = by % items.length;
  return [...items.slice(k), ...items.slice(0, k)];
}

const round3 = (ms: number) => Math.round(ms * 1000) / 1000;

async function routeCheck() {
  const controls: [Route, Shape, number][] = [['fetch', 'str', 8191], ['fetch', 'str', 8192]];
  // Raw-cut study: the default raw cut at 1,023 / 1,024 bytes, as the JSON cut at 8,191 / 8,192.
  if (cfg.routes.some(isRaw)) controls.push(['rawfetch', 'rand', RAW_CUT - 1], ['rawfetch', 'rand', RAW_CUT]);
  for (const shape of cfg.shapes) for (const n of cfg.sizes) for (const route of cfg.routes) controls.push([route, shape, n]);
  for (const [route, shape, n] of controls) {
    const before = fetches;
    // Both direct routes bypass fetch. In the optional channel parse experiment, also
    // count parses of the seeded payload during controls only, before latency sampling.
    const probe = cfg.mode === 'channel' && cfg.routes.includes('parse') && (route === 'parse' || route === 'direct');
    let parses = 0;
    const originalParse = JSON.parse;
    if (probe) JSON.parse = (text, reviver) => {
      if (typeof text === 'string' && text.startsWith('{"s":"')) parses++;
      return originalParse(text, reviver);
    };
    try {
      await timed(route, shape, n);
    } finally {
      if (probe) JSON.parse = originalParse;
    }
    const used = fetches - before;
    const expected = route === 'direct' || route === 'parse' || route === 'rawdirect' ||
      (route === 'fetch' && n < DEFAULT_CUT) || ((route === 'binary' || route === 'rawfetch') && n < RAW_CUT) ? 0 : 1;
    log('ROUTE', {route, shape, n, fetches: used, parses: probe ? parses : undefined});
    if (used !== expected) fail(`route ${route}/${shape}/${n}: fetches=${used}`);
    if (probe && parses !== Number(route === 'parse' && n > 10240)) {
      fail(`route ${route}/${shape}/${n}: parses=${parses}`);
    }
  }
}

async function latency() {
  for (let round = 1; round <= cfg.rounds; round++) {
    const cases: {shape: Shape, n: number}[] = [];
    for (const shape of cfg.shapes) for (const n of cfg.sizes) cases.push({shape, n});
    if (round % 2 === 0) cases.reverse();
    for (const {shape, n} of cases) {
      if (skipCommittedBlock()) continue;
      status.textContent = `round ${round} · ${shape} · ${n} B`;
      const times = byRoute<number>();
      const first: string[] = [];
      for (let i = -cfg.warm; i < cfg.iters; i++) {
        const order = rotate(cfg.routes, i + cfg.warm + round);
        for (const route of order) {
          const ms = await timed(route, shape, n, cfg.batch);
          if (i >= 0) {
            times[route].push(cfg.batch > 1 ? Math.round(ms * 1e4) / 1e4 : round3(ms));
            samples++;
          }
        }
        if (i >= 0) first.push(order[0]);
      }
      log('LAT', {round, shape, n, times, first});
      if (build.os === 'ios') await flush();
    }
    if (skipCommittedBlock()) continue;
    log('ROUND_DONE', {round, samples});
    await flush();
  }
}

// Hidden cost: longest Android main-thread message and longest rAF interval during each call.
async function uiCost() {
  const frames: number[] = [];
  let running = true;
  const loop = (t: number) => {
    frames.push(t);
    if (frames.length > 4096) frames.splice(0, 2048);
    if (running) requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
  await wait(500);
  const idle: number[] = [];
  for (let i = 1; i < frames.length; i++) idle.push(frames[i] - frames[i - 1]);
  B.uiMonitor(true);
  try {
    for (const shape of cfg.shapes) {
      for (const n of scaled(UI_SIZES)) {
        if (skipCommittedBlock()) continue;
        const rows = byRoute<{ms: number, mainUs: number, rafMs: number}>();
        for (let i = -2; i < 15; i++) {
          for (const route of rotate(cfg.routes, i + 2)) {
            await prepare(route);
            await frame();
            const s = seed++;
            const last = frames[frames.length - 1];
            B.uiReset();
            const start = performance.now();
            const value = await call(route, shape, n, s);
            const ms = performance.now() - start;
            const mainUs = B.uiMaxUs();
            const after = await frame();
            await settle();
            const window_ = frames.filter(t => t >= last && t <= after);
            let raf = 0;
            for (let k = 1; k < window_.length; k++) raf = Math.max(raf, window_[k] - window_[k - 1]);
            check(value, shape, n, s);
            if (i >= 0) rows[route].push({ms: round3(ms), mainUs, rafMs: round3(raf)});
          }
        }
        log('UI', {shape, n, rows});
        await flush();
      }
    }
  } finally {
    B.uiMonitor(false);
    running = false;
  }
  idle.sort((a, b) => a - b);
  if (!skipCommittedBlock()) {
    log('UI_IDLE', {frameMs: round3(idle[idle.length >> 1] ?? 0)});
    if (build.os === 'ios') await flush();
  }
}

// Main-thread CSS animation: `left` and `background-color` cannot run on the compositor, so every
// frame needs style, layout and paint on the renderer main thread.
async function cssAnimation() {
  const style = document.createElement('style');
  style.textContent = '@keyframes cutsweep-slide { from { left: 0; background-color: #c33; } to { left: 240px; background-color: #36c; } }' +
    '.cutsweep-box { position: relative; width: 40px; height: 12px; margin: 2px 0; animation: cutsweep-slide 1s linear infinite alternate; }';
  document.head.appendChild(style);
  const stage = document.createElement('div');
  for (let i = 0; i < 12; i++) {
    const box = document.createElement('div');
    box.className = 'cutsweep-box';
    box.style.animationDelay = (-i / 12) + 's';
    stage.appendChild(box);
  }
  document.body.appendChild(stage);
  const first = stage.firstElementChild as HTMLElement;
  const a = getComputedStyle(first).left;
  await wait(150);
  return {stage, moving: getComputedStyle(first).left !== a};
}

// Per-call blocking: JS long tasks (>= 50 ms), longest JS main-thread task measured with a MessageChannel
// loop, dropped frames (rAF) and longest Android main Looper message.
async function longTasks() {
  const tasks: {start: number, end: number}[] = [];
  let observer: PerformanceObserver | undefined;
  let longtaskSupported = false;
  try {
    observer = new PerformanceObserver(list => {
      for (const e of list.getEntries()) tasks.push({start: e.startTime, end: e.startTime + e.duration});
    });
    observer.observe({entryTypes: ['longtask']});
    // WebKit can ignore an unsupported entry type without throwing.
    longtaskSupported = PerformanceObserver.supportedEntryTypes?.includes('longtask') ?? true;
  } catch { /* sem suporte */ }

  // Message loop: the largest gap between ticks is the longest task that ran on the JS thread in between.
  // Every ~4 ms the loop goes through a setTimeout so it does not monopolize the queue. Without it,
  // timers never fire on WebView 61.
  const channel = new MessageChannel();
  let ticking = true;
  let lastTick = performance.now();
  let lastYield = lastTick;
  let maxGap = 0;
  const next = () => { if (ticking) channel.port2.postMessage(0); };
  channel.port1.onmessage = () => {
    const now = performance.now();
    if (now - lastTick > maxGap) maxGap = now - lastTick;
    lastTick = now;
    if (now - lastYield > 4) {
      lastYield = now;
      setTimeout(next, 0);
    } else {
      next();
    }
  };
  next();

  const frames: number[] = [];
  let running = true;
  const loop = (t: number) => {
    frames.push(t);
    if (frames.length > 4096) frames.splice(0, 2048);
    if (running) requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);

  let animMoving: boolean | undefined;
  let stage: HTMLElement | undefined;
  if (cfg.ltAnim) ({stage, moving: animMoving} = await cssAnimation());

  // Idle baseline: the same measurements in 100 ms windows without IPC.
  await wait(500);
  const idleFrames: number[] = [];
  for (let i = 1; i < frames.length; i++) idleFrames.push(frames[i] - frames[i - 1]);
  idleFrames.sort((a, b) => a - b);
  const frameMs = idleFrames[idleFrames.length >> 1] || 16.7;
  const idleGaps: number[] = [];
  for (let i = 0; i < 20; i++) {
    maxGap = 0;
    await wait(100);
    idleGaps.push(round3(maxGap));
  }

  const windows: {shape: Shape, n: number, route: Route, round: number, start: number, end: number,
                  ms: number, jsMaxMs: number, mainUs: number, rafMaxMs: number, dropped: number}[] = [];
  B.uiMonitor(true);
  try {
    for (let round = 1; round <= cfg.ltRounds; round++) {
      const cases: {shape: Shape, n: number}[] = [];
      for (const shape of cfg.shapes) for (const n of cfg.ltSizes) cases.push({shape, n});
      if (round % 2 === 0) cases.reverse();
      for (const {shape, n} of cases) {
        status.textContent = `long tasks · round ${round} · ${shape} · ${n} B`;
        for (let i = -3; i < cfg.ltIters; i++) {
          for (const route of rotate(cfg.routes, i + 3 + round)) {
            await prepare(route);
            await frame();
            const s = seed++;
            const last = frames[frames.length - 1];
            B.uiReset();
            maxGap = 0;
            const start = performance.now();
            const value = await call(route, shape, n, s);
            const ms = performance.now() - start;
            const mainUs = B.uiMaxUs();
            const after = await frame();
            await settle();
            const jsMaxMs = maxGap;
            const window_ = frames.filter(t => t >= last && t <= after);
            let rafMaxMs = 0;
            let dropped = 0;
            for (let k = 1; k < window_.length; k++) {
              const gap = window_[k] - window_[k - 1];
              rafMaxMs = Math.max(rafMaxMs, gap);
              dropped += Math.max(0, Math.round(gap / frameMs) - 1);
            }
            check(value, shape, n, s);
            if (i >= 0) {
              windows.push({shape, n, route, round, start, end: after, ms: round3(ms), jsMaxMs: round3(jsMaxMs),
                            mainUs, rafMaxMs: round3(rafMaxMs), dropped});
            }
          }
        }
      }
    }
  } finally {
    B.uiMonitor(false);
    running = false;
  }
  await wait(300);
  ticking = false;
  observer?.disconnect();
  const rows = windows.map(w => {
    const hits = tasks.filter(t => t.end > w.start && t.start < w.end);
    return {shape: w.shape, n: w.n, route: w.route, round: w.round, ms: w.ms, jsMaxMs: w.jsMaxMs, mainUs: w.mainUs,
            rafMaxMs: w.rafMaxMs, dropped: w.dropped, longTasks: hits.length,
            longTaskMaxMs: round3(hits.reduce((m, t) => Math.max(m, t.end - t.start), 0))};
  });
  for (let k = 0; k < rows.length; k += 40) log('LT', {rows: rows.slice(k, k + 40)});
  if (build.os !== 'ios') await flush();
  stage?.remove();
  log('LT_IDLE', {frameMs: round3(frameMs), jsMaxMs: idleGaps, longtaskSupported, longTasksTotal: tasks.length,
                 cssAnimation: cfg.ltAnim, animMoving});
}

// Streaming: Rust sends one `streamTotal`-byte payload as consecutive `chunk`-byte Channel messages without
// waiting (stream_raw). Messages carry their index; the fetch path can deliver them out of order, so they
// are placed by index. The timer stops when the last chunk arrives.
function streamCall(shape: Shape, total: number, chunk: number, seed: number): Promise<ArrayBuffer[]> {
  const T = window.__TAURI_INTERNALS__;
  const count = Math.ceil(total / chunk);
  return new Promise((resolve, reject) => {
    const parts: ArrayBuffer[] = new Array(count);
    let got = 0;
    let end = false;
    const id = T.transformCallback((data: any) => {
      if (data && data.end) {
        end = true;
      } else if (parts[data.index] === undefined) {
        parts[data.index] = data.message;
        if (++got === count) resolve(parts);
      }
      if (end && got === count) T.unregisterCallback(id);
    });
    inFlight = T.invoke('stream_raw', {shape, total, chunk, seed, channel: '__CHANNEL__:' + id}).then(() => undefined, error => {
      T.unregisterCallback(id);
      reject(error);
    });
  });
}

// Per stream: time to the last chunk, channel fetches (one per chunk at or above the raw cut, none for
// rawdirect), largest JS tick gap, longest frame interval, dropped frames, JS long tasks (>= 50 ms) and
// longest Android main Looper message; optionally with the main-thread CSS animation (ltAnim=1).
async function stream() {
  const tasks: {start: number, end: number}[] = [];
  let observer: PerformanceObserver | undefined;
  let longtaskSupported = false;
  try {
    observer = new PerformanceObserver(list => {
      for (const e of list.getEntries()) tasks.push({start: e.startTime, end: e.startTime + e.duration});
    });
    observer.observe({entryTypes: ['longtask']});
    longtaskSupported = PerformanceObserver.supportedEntryTypes?.includes('longtask') ?? true;
  } catch { /* sem suporte */ }
  // The same MessageChannel tick loop and rAF loop as longTasks().
  const ticks = new MessageChannel();
  let ticking = true;
  let lastTick = performance.now();
  let lastYield = lastTick;
  let maxGap = 0;
  const next = () => { if (ticking) ticks.port2.postMessage(0); };
  ticks.port1.onmessage = () => {
    const now = performance.now();
    if (now - lastTick > maxGap) maxGap = now - lastTick;
    lastTick = now;
    if (now - lastYield > 4) {
      lastYield = now;
      setTimeout(next, 0);
    } else {
      next();
    }
  };
  next();
  const frames: number[] = [];
  let running = true;
  const loop = (t: number) => {
    frames.push(t);
    if (frames.length > 8192) frames.splice(0, 4096);
    if (running) requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
  let animMoving: boolean | undefined;
  let stage: HTMLElement | undefined;
  if (cfg.ltAnim) ({stage, moving: animMoving} = await cssAnimation());
  await wait(500);
  const idleFrames: number[] = [];
  for (let i = 1; i < frames.length; i++) idleFrames.push(frames[i] - frames[i - 1]);
  idleFrames.sort((a, b) => a - b);
  const frameMs = idleFrames[idleFrames.length >> 1] || 16.7;

  const total = cfg.streamTotal;
  const windows: {round: number, shape: Shape, chunk: number, route: Route, start: number, end: number,
                  ms: number, jsMaxMs: number, mainUs: number, rafMaxMs: number, dropped: number}[] = [];
  B.uiMonitor(true);
  try {
    for (let round = 1; round <= cfg.streamRounds; round++) {
      const cases: {shape: Shape, chunk: number}[] = [];
      for (const shape of cfg.shapes) for (const chunk of cfg.streamChunks) cases.push({shape, chunk});
      if (round % 2 === 0) cases.reverse();
      for (const {shape, chunk} of cases) {
        for (let i = -1; i < cfg.streamIters; i++) {
          for (const route of rotate(cfg.routes, i + 1 + round)) {
            status.textContent = `stream · round ${round} · ${total} B in ${chunk} B chunks · ${route}`;
            await prepare(route);
            await frame();
            const s = seed++;
            const last = frames[frames.length - 1];
            const before = fetches;
            B.uiReset();
            maxGap = 0;
            const start = performance.now();
            const parts = await streamCall(shape, total, chunk, s);
            const ms = performance.now() - start;
            const mainUs = B.uiMaxUs();
            const jsMaxMs = maxGap;
            const after = await frame();
            await settle();
            const used = fetches - before;
            const expected = route === 'rawfetch' && chunk >= RAW_CUT ? parts.length : 0;
            if (used !== expected) fail(`stream ${route}/${chunk}: fetches=${used}, expected ${expected}`);
            const window_ = frames.filter(t => t >= last && t <= after);
            let rafMaxMs = 0;
            let dropped = 0;
            for (let k = 1; k < window_.length; k++) {
              const gap = window_[k] - window_[k - 1];
              rafMaxMs = Math.max(rafMaxMs, gap);
              dropped += Math.max(0, Math.round(gap / frameMs) - 1);
            }
            const joined = new Uint8Array(total);
            let at = 0;
            for (const part of parts) {
              if (!(part instanceof ArrayBuffer)) fail(`stream ${route}/${chunk}: chunk is not an ArrayBuffer`);
              joined.set(new Uint8Array(part), at);
              at += part.byteLength;
            }
            if (at !== total) fail(`stream ${route}/${chunk}: ${at} bytes`);
            check(joined.buffer, shape, total, s);
            if (i >= 0) {
              windows.push({round, shape, chunk, route, start, end: after, ms: round3(ms), jsMaxMs: round3(jsMaxMs),
                            mainUs, rafMaxMs: round3(rafMaxMs), dropped});
            }
          }
        }
      }
    }
  } finally {
    B.uiMonitor(false);
    running = false;
  }
  await wait(300);
  ticking = false;
  observer?.disconnect();
  stage?.remove();
  for (let k = 0; k < windows.length; k += 40) {
    log('STREAM', {total, rows: windows.slice(k, k + 40).map(w => {
      const hits = tasks.filter(t => t.end > w.start && t.start < w.end);
      return {round: w.round, shape: w.shape, chunk: w.chunk, route: w.route, ms: w.ms, jsMaxMs: w.jsMaxMs,
              mainUs: w.mainUs, rafMaxMs: w.rafMaxMs, dropped: w.dropped, longTasks: hits.length,
              longTaskMaxMs: round3(hits.reduce((m, t) => Math.max(m, t.end - t.start), 0))};
    })});
  }
  log('STREAM_IDLE', {frameMs: round3(frameMs), longtaskSupported, cssAnimation: cfg.ltAnim, animMoving});
  await flush();
}

// Spaced calls: Chromium's preflight cache expires after 5 s without Access-Control-Max-Age.
// The raw-cut study spaces `rand` bytes instead of JSON strings.
async function sparse() {
  const raw = rawStudy();
  const pair: Route[] = raw ? ['rawdirect', 'rawfetch'] : ['direct', 'fetch'];
  const shape: Shape = raw ? 'rand' : 'str';
  for (const n of scaled(SPARSE_SIZES)) {
    if (skipCommittedBlock()) continue;
    const times: Record<string, number[]> = {};
    for (const route of pair) times[route] = [];
    for (let i = 0; i < 6; i++) {
      for (const route of rotate(pair, i)) {
        await prepare(route);
        status.textContent = `spaced · ${n} B · ${route} · ${i + 1}/6`;
        await wait(6500);
        times[route].push(round3(await timed(route, shape, n)));
      }
    }
    log('SPARSE', raw ? {shape, n, times} : {n, times});
    await flush();
  }
}

async function androidBridge() {
  for (let i = 0; i < 100 && !window.CutBench; i++) await wait(50);
  return window.CutBench ?? fail('CutBench bridge missing');
}

async function main() {
  await bridge();
  const retries = await ipcReady();
  build = await invoke('bench_config');
  if (build.os === 'android') B = await androidBridge();
  const extras = JSON.parse(B.config());
  // Launch arguments (desktop, iOS) or intent extras (Android).
  env = {...build.args, ...extras};
  cfg = readConfig();
  const profile = {...build};
  delete profile.args;
  const resume = profile.checkpoint;
  delete profile.checkpoint;
  if (resume) {
    if (resume.finished) { status.textContent = 'done'; return; }
    started = true;
    committed = resume.blocks;
    samples = resume.samples;
    seed = resume.seed;
    await invoke('set_parse', {on: false});
    await invoke('set_raw_cut', {n: RAW_CUT});
    log('WEBVIEW_RESUME', {committed, samples, nextSeed: seed});
    // Append the marker without changing the last completed checkpoint.
    blocks = committed;
    await flush();
    blocks = 0;
  } else {
    log('ENV', {...env, build: profile, run: env.run ?? null, userAgent: navigator.userAgent, cfg, aclRetries: retries});
    await flush();
  }
  if (cfg.stream && !cfg.routes.every(isRaw)) fail('stream=1 is raw-only: use routes=rawdirect,rawfetch');
  if (cfg.shapes.includes('rand') && !cfg.routes.every(isRaw)) {
    fail('shape rand is raw-only: use routes=rawdirect,rawfetch');
  }
  if (cfg.mode === 'invoke' && build.os !== 'android') {
    fail(`mode=invoke: on ${build.os} invoke responses do not go through the JSON cut; use mode=channel`);
  }
  if (!skipCommittedBlock()) {
    await routeCheck();
    log('ROUTES_OK', {});
    await flush();
  }
  if (cfg.rounds > 0) await latency();
  if (cfg.ui) await uiCost();
  if (cfg.sparse) await sparse();
  if (cfg.lt && !skipCommittedBlock()) {
    await longTasks();
    if (build.os === 'ios') await flush();
  }
  if (cfg.stream && !skipCommittedBlock()) await stream();
  await prepare('fetch');
  finished = true;
  log('DONE', {calls: seed - 1, samples, run: env.run ?? null});
  await flush();
  status.textContent = 'done';
}

main().then(() => 0, async (error: any) => {
  status.textContent = 'failed: ' + error;
  log('FAILED', {error: String(error?.stack ?? error), run: env?.run ?? null});
  try { await flush(); } catch { /* sem IPC */ }
  return 1;
}).then(code => {
  if (cfg ? cfg.exit : build?.args?.exit === '1') invoke('bench_exit', {code});
});
