/*
 * Reading progress shared by the library and every book page.
 *
 * Storage: one JSON file (progress.json) on the `progress` branch of this repository,
 * read and written through the GitHub contents API. Anyone can read it (the repo is public);
 * only a browser holding a GitHub token with write access to the repository can change it.
 *
 * Password: the token is never typed on each laptop. Once, during setup, the token is
 * encrypted with a password (PBKDF2-SHA-256, 600,000 iterations -> AES-256-GCM) and the
 * ciphertext is saved as vault.json on the same branch. On any other browser, the password
 * decrypts the vault and the token is kept in that browser's localStorage until "Lock".
 *
 * State format (v2):
 *   { v: 2, b: { "<book>": { d: { "<section key>": [1|0, timestamp] }, p: ["<section key>", timestamp] } } }
 * Every value carries its own timestamp, so two laptops merge without losing work:
 * for each section and each pin, the most recent change wins.
 */
(function () {
  "use strict";

  const REPO = "imadbenmadi/learn";
  const BRANCH = "progress";
  const API = `https://api.github.com/repos/${REPO}/contents/`;
  const LS_STATE = "uth-state-v2";
  const LS_TOKEN = "uth-token";
  const LS_LEGACY = "uth-progress-v1";
  const PBKDF2_ITERATIONS = 600000;
  const SAVE_DELAY_MS = 1200;

  const listeners = new Set();
  let state = readJSON(LS_STATE) || { v: 2, b: {} };
  let remoteSha = null;
  let status = "loading";          // loading | locked | synced | saving | offline | error
  let lastError = "";
  let saveTimer = null;
  let saving = null;

  /* ---------- small helpers ---------- */

  function readJSON(key) {
    try { return JSON.parse(localStorage.getItem(key)); } catch (e) { return null; }
  }
  function writeLocal(key, value) {
    try { localStorage.setItem(key, typeof value === "string" ? value : JSON.stringify(value)); } catch (e) { /* storage blocked */ }
  }
  function token() {
    try { return localStorage.getItem(LS_TOKEN); } catch (e) { return null; }
  }
  function emit() {
    for (const fn of listeners) { try { fn(); } catch (e) { console.error(e); } }
  }
  function setStatus(next, error) {
    status = next; lastError = error || ""; emit();
  }
  const b64encode = (bytes) => btoa(String.fromCharCode(...bytes));
  const b64decode = (text) => Uint8Array.from(atob(text.replace(/\s/g, "")), (c) => c.charCodeAt(0));
  const utf8 = new TextEncoder();
  const fromUtf8 = new TextDecoder();
  function book(n) {
    const key = String(n);
    if (!state.b[key]) state.b[key] = { d: {}, p: null };
    return state.b[key];
  }

  /* ---------- merge: per value, newest timestamp wins ---------- */

  function merge(a, b) {
    const out = { v: 2, b: {} };
    for (const n of new Set([...Object.keys(a.b || {}), ...Object.keys(b.b || {})])) {
      const x = (a.b || {})[n] || { d: {} }, y = (b.b || {})[n] || { d: {} };
      const d = {};
      for (const k of new Set([...Object.keys(x.d || {}), ...Object.keys(y.d || {})])) {
        const vx = (x.d || {})[k], vy = (y.d || {})[k];
        d[k] = !vx ? vy : !vy ? vx : (vy[1] > vx[1] ? vy : vx);
      }
      const px = x.p, py = y.p;
      out.b[n] = { d, p: !px ? py || null : !py ? px : (py[1] > px[1] ? py : px) };
    }
    return out;
  }
  const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

  /* ---------- GitHub contents API ---------- */

  async function gh(path, options = {}, useToken = true) {
    const headers = { Accept: "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28" };
    const t = useToken ? token() : null;
    if (t) headers.Authorization = `Bearer ${t}`;
    if (options.body) headers["Content-Type"] = "application/json";
    return fetch(path, { ...options, headers, cache: "no-store" });
  }

  async function readFile(name, useToken = true) {
    const res = await gh(`${API}${name}?ref=${BRANCH}`, {}, useToken);
    if (res.status === 404) return { sha: null, data: null };
    if (res.status === 401 && useToken) throw Object.assign(new Error("token rejected"), { code: 401 });
    if (!res.ok) throw new Error(`GitHub read failed (${res.status})`);
    const body = await res.json();
    return { sha: body.sha, data: JSON.parse(fromUtf8.decode(b64decode(body.content))) };
  }

  async function writeFile(name, data, sha, message) {
    const content = b64encode(utf8.encode(JSON.stringify(data, null, 1)));
    const res = await gh(`${API}${name}`, {
      method: "PUT",
      body: JSON.stringify({ message, content, branch: BRANCH, ...(sha ? { sha } : {}) }),
    });
    if (res.status === 409 || res.status === 422) return { conflict: true };
    if (res.status === 401 || res.status === 403) throw Object.assign(new Error("token has no write access"), { code: res.status });
    if (!res.ok) throw new Error(`GitHub write failed (${res.status})`);
    return { sha: (await res.json()).content.sha };
  }

  /* ---------- load and save ---------- */

  async function pull() {
    try {
      const { sha, data } = await readFile("progress.json", !!token());
      remoteSha = sha;
      const remote = data && data.v === 2 ? data : { v: 2, b: {} };
      if (token()) {
        const merged = merge(remote, state);
        const needsPush = !same(merged, remote);
        state = merged;
        writeLocal(LS_STATE, state);
        applyLegacy();
        setStatus("synced");
        if (needsPush || legacyApplied) scheduleSave(0);
      } else {
        state = remote;                       // read-only: mirror the shared record
        writeLocal(LS_STATE, state);
        setStatus("locked");
      }
    } catch (e) {
      if (e.code === 401) { forget(); return pull(); }
      setStatus(navigator.onLine === false ? "offline" : "error", e.message);
    }
  }

  function scheduleSave(delay = SAVE_DELAY_MS) {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(save, delay);
  }

  async function save() {
    if (!token()) return;
    if (saving) { scheduleSave(); return; }
    setStatus("saving");
    saving = (async () => {
      for (let attempt = 0; attempt < 4; attempt++) {
        const result = await writeFile("progress.json", state, remoteSha, "Update reading progress");
        if (!result.conflict) { remoteSha = result.sha; return; }
        const { sha, data } = await readFile("progress.json");   // another laptop wrote first
        remoteSha = sha;
        state = merge(data || { v: 2, b: {} }, state);
        writeLocal(LS_STATE, state);
        emit();
      }
      throw new Error("could not save after several conflicts");
    })();
    try {
      await saving;
      setStatus("synced");
    } catch (e) {
      if (e.code === 401 || e.code === 403) forget();
      setStatus(navigator.onLine === false ? "offline" : "error", e.message);
    } finally {
      saving = null;
    }
  }

  /* ---------- old per-book status (version 1 of the library) ---------- */

  let legacyApplied = false;
  function applyLegacy() {
    const old = readJSON(LS_LEGACY);
    if (!old || !window.SECTIONS) return;
    const now = Date.now();
    for (const [n, entry] of Object.entries(old)) {
      if (!entry || entry.status !== "done" || !window.SECTIONS[n]) continue;
      const d = book(n).d;
      for (const chapter of window.SECTIONS[n]) for (const [k] of chapter.s) if (!d[k]) d[k] = [1, now];
    }
    try { localStorage.removeItem(LS_LEGACY); } catch (e) { /* ignore */ }
    legacyApplied = true;
  }

  /* ---------- password vault ---------- */

  async function deriveKey(password, salt) {
    const base = await crypto.subtle.importKey("raw", utf8.encode(password), "PBKDF2", false, ["deriveKey"]);
    return crypto.subtle.deriveKey(
      { name: "PBKDF2", salt, iterations: PBKDF2_ITERATIONS, hash: "SHA-256" },
      base, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
  }

  async function checkToken(candidate) {
    const res = await fetch(`https://api.github.com/repos/${REPO}`, {
      headers: { Accept: "application/vnd.github+json", Authorization: `Bearer ${candidate}` }, cache: "no-store",
    });
    if (res.status === 401) throw new Error("GitHub rejected this token.");
    if (!res.ok) throw new Error(`GitHub answered ${res.status}.`);
    const repo = await res.json();
    if (!repo.permissions || !repo.permissions.push) throw new Error("This token cannot write to the repository.");
  }

  async function setup(newToken, password) {
    newToken = newToken.trim();
    if (password.length < 10) throw new Error("Use a password of at least 10 characters.");
    await checkToken(newToken);
    writeLocal(LS_TOKEN, newToken);
    const salt = crypto.getRandomValues(new Uint8Array(16));
    const iv = crypto.getRandomValues(new Uint8Array(12));
    const key = await deriveKey(password, salt);
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, utf8.encode(newToken)));
    const vault = { v: 1, kdf: "PBKDF2-SHA256", iterations: PBKDF2_ITERATIONS, salt: b64encode(salt), iv: b64encode(iv), ct: b64encode(ct) };
    const existing = await readFile("vault.json");
    const result = await writeFile("vault.json", vault, existing.sha, "Update sync vault");
    if (result.conflict) throw new Error("The vault changed meanwhile; try again.");
    await pull();
  }

  async function unlock(password) {
    const { data: vault } = await readFile("vault.json", false);
    if (!vault) throw new Error("Sync is not set up yet. Use “Set up sync” once with a GitHub token.");
    const key = await deriveKey(password, b64decode(vault.salt));
    let plain;
    try {
      plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv: b64decode(vault.iv) }, key, b64decode(vault.ct));
    } catch (e) {
      throw new Error("Wrong password.");
    }
    const t = fromUtf8.decode(plain);
    await checkToken(t);
    writeLocal(LS_TOKEN, t);
    await pull();
  }

  function forget() {
    try { localStorage.removeItem(LS_TOKEN); } catch (e) { /* ignore */ }
  }
  function lock() { forget(); pull(); }

  /* ---------- public API ---------- */

  function change(n, mutate) {
    if (!token()) return false;
    mutate(book(n));
    writeLocal(LS_STATE, state);
    emit();
    scheduleSave();
    return true;
  }

  window.UTH = {
    get status() { return status; },
    get error() { return lastError; },
    get unlocked() { return !!token(); },
    onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); },
    isDone: (n, k) => { const v = book(n).d[k]; return !!(v && v[0]); },
    setDone: (n, keys, done) => change(n, (b) => {
      const t = Date.now();
      for (const k of [].concat(keys)) b.d[k] = [done ? 1 : 0, t];
    }),
    pin: (n, k) => change(n, (b) => { b.p = [k, Date.now()]; }),
    getPin: (n) => { const p = book(n).p; return p ? p[0] : null; },
    latestPin() {
      let best = null;
      for (const [n, b] of Object.entries(state.b)) if (b.p && (!best || b.p[1] > best.t)) best = { book: +n, key: b.p[0], t: b.p[1] };
      return best;
    },
    lastActivity(n) {
      const b = book(n); let t = b.p ? b.p[1] : 0;
      for (const v of Object.values(b.d)) if (v[1] > t) t = v[1];
      return t;
    },
    exportState: () => JSON.parse(JSON.stringify(state)),
    setup, unlock, lock,
    refresh: pull,
    ready: null,
  };

  window.addEventListener("online", () => pull());
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible" && !saving) pull(); });
  window.addEventListener("pagehide", () => { if (saveTimer) save(); });
  window.UTH.ready = pull();
})();
