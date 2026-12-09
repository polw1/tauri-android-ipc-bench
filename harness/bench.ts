// Sweep of Tauri's IPC direct-delivery cut on Android.
// Bundled with esbuild (target chrome61).

declare global {
  interface Window {
    CutBench: {
      config(): string; log(message: string): void;
      uiMonitor(on: boolean): void; uiReset(): void; uiMaxUs(): number;
    };
    __TAURI_INTERNALS__: {invoke(cmd: string, args?: unknown): Promise<any>};
  }
}

type Route = 'direct' | 'parse' | 'fetch' | 'binary';
type Shape = 'str' | 'rows';

const DEFAULT_CUT = 8192;
const HIGH_CUT = 1 << 22;
const status = document.querySelector('#status')!;
const decoder = new TextDecoder();
const wait = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));
const frame = () => new Promise<number>(resolve => requestAnimationFrame(resolve));

function fail(message: string): never {
  throw new Error(message);
}

async function bridge() {
  for (let i = 0; i < 100; i++) {
    if (window.CutBench && window.__TAURI_INTERNALS__) return;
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

let B: Window['CutBench'];
let env: Record<string, any>;
let cfg: ReturnType<typeof readConfig>;
const list = (key: string, fallback: string) => String(env[key] ?? fallback).split(',').filter(Boolean);
const readConfig = () => ({
  sizes: list('sizes', '8192,12288,16384,24576,32768,49152,65536,98304,131072,196608,262144,393216,524288,1048576').map(Number),
  shapes: list('shapes', 'str,rows') as Shape[],
  routes: list('routes', 'direct,parse,fetch,binary') as Route[],
  rounds: Number(env.rounds ?? 3),
  iters: Number(env.iters ?? 40),
  warm: Number(env.warm ?? 5),
  ui: env.ui !== '0',
  sparse: env.sparse !== '0',
  lt: env.lt === '1',
  ltSizes: list('ltSizes', '32768,65536').map(Number),
  ltRounds: Number(env.ltRounds ?? 3),
  ltIters: Number(env.ltIters ?? 20),
  ltAnim: env.ltAnim === '1',
});
const invoke = (cmd: string, args?: unknown) => window.__TAURI_INTERNALS__.invoke(cmd, args);
const log = (tag: string, data: unknown) => B.log(tag + ' ' + JSON.stringify(data));

let fetches = 0;
const originalFetch = window.fetch;
window.fetch = function (input: RequestInfo | URL, init?: RequestInit) {
  const url = typeof input === 'string' ? input : input instanceof URL ? input.href : input.url;
  if (url.includes('__TAURI_CHANNEL__')) fetches++;
  return originalFetch.call(this, input, init);
};

let cut = DEFAULT_CUT;
let parse = false;
async function setCut(value: number) {
  if (cut !== value) {
    await invoke('set_cut', {n: value});
    cut = value;
  }
}

// Sets the cut and the eval mode for the route, outside the timed interval.
async function prepare(route: Route) {
  const direct = route === 'direct' || route === 'parse';
  await setCut(direct ? HIGH_CUT : DEFAULT_CUT);
  if (parse !== (route === 'parse')) {
    await invoke('set_parse', {on: route === 'parse'});
    parse = route === 'parse';
  }
}

async function call(route: Route, shape: Shape, n: number, seed: number) {
  switch (route) {
    case 'direct':
    case 'parse':
    case 'fetch':
      return invoke('payload', {shape, n, seed});
    case 'binary': {
      const buffer = await invoke('payload_raw', {shape, n, seed});
      if (!(buffer instanceof ArrayBuffer)) fail('binary: not an ArrayBuffer');
      return JSON.parse(decoder.decode(buffer));
    }
  }
}

function check(value: any, shape: Shape, n: number, seed: number) {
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
async function timed(route: Route, shape: Shape, n: number) {
  await prepare(route);
  const s = seed++;
  const start = performance.now();
  const value = await call(route, shape, n, s);
  const ms = performance.now() - start;
  check(value, shape, n, s);
  return ms;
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
  for (const shape of cfg.shapes) for (const n of cfg.sizes) for (const route of cfg.routes) controls.push([route, shape, n]);
  for (const [route, shape, n] of controls) {
    const before = fetches;
    await timed(route, shape, n);
    const used = fetches - before;
    const expected = route === 'direct' || route === 'parse' || (route === 'fetch' && n < DEFAULT_CUT) ? 0 : 1;
    log('ROUTE', {route, shape, n, fetches: used});
    if (used !== expected) fail(`route ${route}/${shape}/${n}: fetches=${used}`);
  }
}

async function latency() {
  for (let round = 1; round <= cfg.rounds; round++) {
    const cases: {shape: Shape, n: number}[] = [];
    for (const shape of cfg.shapes) for (const n of cfg.sizes) cases.push({shape, n});
    if (round % 2 === 0) cases.reverse();
    for (const {shape, n} of cases) {
      status.textContent = `round ${round} · ${shape} · ${n} B`;
      const times = byRoute<number>();
      const first: string[] = [];
      for (let i = -cfg.warm; i < cfg.iters; i++) {
        const order = rotate(cfg.routes, i + cfg.warm + round);
        for (const route of order) {
          const ms = await timed(route, shape, n);
          if (i >= 0) times[route].push(round3(ms));
        }
        if (i >= 0) first.push(order[0]);
      }
      log('LAT', {round, shape, n, times, first});
    }
    log('ROUND_DONE', {round});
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
      for (const n of [16384, 65536, 262144, 1048576]) {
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
            const window_ = frames.filter(t => t >= last && t <= after);
            let raf = 0;
            for (let k = 1; k < window_.length; k++) raf = Math.max(raf, window_[k] - window_[k - 1]);
            check(value, shape, n, s);
            if (i >= 0) rows[route].push({ms: round3(ms), mainUs, rafMs: round3(raf)});
          }
        }
        log('UI', {shape, n, rows});
      }
    }
  } finally {
    B.uiMonitor(false);
    running = false;
  }
  idle.sort((a, b) => a - b);
  log('UI_IDLE', {frameMs: round3(idle[idle.length >> 1] ?? 0)});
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
    longtaskSupported = true;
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

  // Main-thread CSS animation: `left` and `background-color` cannot run on the compositor, so every
  // frame needs style, layout and paint on the renderer main thread.
  let animMoving: boolean | undefined;
  let stage: HTMLElement | undefined;
  if (cfg.ltAnim) {
    const style = document.createElement('style');
    style.textContent = '@keyframes cutsweep-slide { from { left: 0; background-color: #c33; } to { left: 240px; background-color: #36c; } }' +
      '.cutsweep-box { position: relative; width: 40px; height: 12px; margin: 2px 0; animation: cutsweep-slide 1s linear infinite alternate; }';
    document.head.appendChild(style);
    stage = document.createElement('div');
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
    animMoving = getComputedStyle(first).left !== a;
  }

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
  stage?.remove();
  log('LT_IDLE', {frameMs: round3(frameMs), jsMaxMs: idleGaps, longtaskSupported, longTasksTotal: tasks.length,
                 cssAnimation: cfg.ltAnim, animMoving});
}

// Spaced calls: Chromium's preflight cache expires after 5 s without Access-Control-Max-Age.
async function sparse() {
  for (const n of [16384, 65536]) {
    const times: Record<string, number[]> = {direct: [], fetch: []};
    for (let i = 0; i < 6; i++) {
      for (const route of rotate(['direct', 'fetch'] as Route[], i)) {
        await prepare(route);
        status.textContent = `spaced · ${n} B · ${route} · ${i + 1}/6`;
        await wait(6500);
        times[route].push(round3(await timed(route, 'str', n)));
      }
    }
    log('SPARSE', {n, times});
  }
}

async function main() {
  await bridge();
  B = window.CutBench;
  env = JSON.parse(B.config());
  cfg = readConfig();
  const retries = await ipcReady();
  log('ENV', {...env, userAgent: navigator.userAgent, cfg, aclRetries: retries});
  await routeCheck();
  log('ROUTES_OK', {});
  if (cfg.rounds > 0) await latency();
  if (cfg.ui) await uiCost();
  if (cfg.sparse) await sparse();
  if (cfg.lt) await longTasks();
  await prepare('fetch');
  log('DONE', {calls: seed - 1});
  status.textContent = 'done';
}

main().catch((error: any) => {
  try { log('FAILED', {error: String(error?.stack ?? error)}); } catch { /* sem ponte */ }
  status.textContent = 'failed: ' + error;
});
