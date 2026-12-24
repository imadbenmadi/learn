/*
 * Reader controls injected into every book page: library link, reading-progress bar,
 * per-section "done" and "pin" buttons, a progress drawer and a "continue where you left off" prompt.
 * Progress itself lives in sync.js (window.UTH).
 */
(function () {
  "use strict";
  const UTH = window.UTH;
  if (!UTH) return;

  const match = location.pathname.match(/books\/(\d+)-[^/]+\/?/);
  const BOOK = match ? String(parseInt(match[1], 10)) : null;
  if (!BOOK) return;
  const LIBRARY = "../../index.html";
  const bookTitle = (document.querySelector(".cover h1") || document.querySelector("h1") || {}).textContent || document.title;

  /* ---------- collect chapters and sections from the page ---------- */

  const chapters = [];
  const byKey = new Map();
  for (const heading of document.querySelectorAll("[data-sec]")) {
    const chapterEl = heading.closest("section.chapter");
    const cid = chapterEl ? chapterEl.id : "misc";
    let chapter = chapters[chapters.length - 1];
    if (!chapter || chapter.id !== cid) {
      const h2 = chapterEl && chapterEl.querySelector("h2.ch");
      const label = chapterEl && chapterEl.querySelector(".chno");
      chapter = { id: cid, title: h2 ? h2.textContent.trim() : cid, label: label ? label.textContent.trim() : "", sections: [] };
      chapters.push(chapter);
    }
    const section = { key: heading.dataset.sec, title: heading.textContent.trim(), el: heading, chapter };
    chapter.sections.push(section);
    byKey.set(section.key, section);
  }
  const allKeys = [...byKey.keys()];
  if (!allKeys.length) return;

  /* ---------- tiny DOM helper ---------- */

  function h(tag, attrs = {}, ...children) {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k === "class") el.className = v;
      else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
      else if (v !== false && v != null) el.setAttribute(k, v === true ? "" : v);
    }
    for (const c of children.flat()) if (c != null) el.append(c);
    return el;
  }
  const ICON = {
    check: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    pin: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3.5h10v17l-5-3.6-5 3.6z"/></svg>',
    home: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
    list: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14M5 12h14M5 17h9"/></svg>',
    close: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  };
  const icon = (name) => { const s = document.createElement("span"); s.className = "rd-ic"; s.innerHTML = ICON[name]; return s; };

  /* ---------- library link inside the existing top navigation ---------- */

  const toc = document.querySelector("nav.toc .scroll") || document.querySelector("nav.toc");
  const homeLink = h("a", { href: LIBRARY, class: "rd-home", title: "Back to the library" }, icon("home"), "Library");
  if (toc) toc.prepend(homeLink);
  else document.body.prepend(h("nav", { class: "rd-fallback-nav" }, homeLink));

  /* ---------- progress bar and floating button ---------- */

  const bar = h("div", { class: "rd-bar", role: "progressbar", "aria-label": "Sections completed", "aria-valuemin": "0", "aria-valuemax": "100" }, h("div"));
  const fabCount = h("span", { class: "rd-fab-count" });
  const fab = h("button", { class: "rd-fab", type: "button", title: "Reading progress", onclick: () => openDrawer() }, icon("list"), fabCount);
  const fabHome = h("a", { class: "rd-fab-home", href: LIBRARY, title: "Back to the library", "aria-label": "Back to the library" }, icon("home"));
  document.body.append(bar, fabHome, fab);

  /* ---------- per-section buttons ---------- */

  for (const s of byKey.values()) {
    const done = h("button", { type: "button", class: "rd-btn rd-done-btn", title: "Mark this section as read",
      onclick: (e) => { e.preventDefault(); toggle(s.key); } }, icon("check"));
    const pin = h("button", { type: "button", class: "rd-btn rd-pin-btn", title: "Pin: continue from here next time",
      onclick: (e) => { e.preventDefault(); pinHere(s.key); } }, icon("pin"));
    s.doneBtn = done; s.pinBtn = pin;
    s.el.classList.add("rd-head");
    s.el.append(h("span", { class: "rd-ctl" }, done, pin));
  }

  /* ---------- drawer ---------- */

  const drawerStats = h("div", { class: "rd-stats" });
  const drawerBar = h("div", { class: "rd-dbar" }, h("div"));
  const syncChip = h("span", { class: "rd-chip" });
  const lockArea = h("div", { class: "rd-lock" });
  const resumeArea = h("div", { class: "rd-resume" });
  const list = h("div", { class: "rd-list" });
  const drawer = h("aside", { class: "rd-drawer", "aria-label": "Reading progress", "aria-hidden": "true" },
    h("div", { class: "rd-dhead" },
      h("div", {}, h("div", { class: "rd-dkick" }, "Reading progress"), h("div", { class: "rd-dtitle" }, bookTitle)),
      h("button", { type: "button", class: "rd-x", title: "Close", onclick: () => closeDrawer() }, icon("close"))),
    drawerBar, h("div", { class: "rd-row" }, drawerStats, syncChip), lockArea, resumeArea, list,
    h("a", { class: "rd-back", href: LIBRARY }, icon("home"), "Back to the library"));
  const scrim = h("div", { class: "rd-scrim", onclick: () => closeDrawer() });
  document.body.append(scrim, drawer);

  const chapterRows = chapters.map((c) => {
    const box = h("input", { type: "checkbox", class: "rd-cbox", title: "Mark the whole chapter",
      onchange: () => { if (!UTH.setDone(BOOK, c.sections.map((s) => s.key), box.checked)) render(); } });
    const count = h("span", { class: "rd-ccount" });
    const items = h("div", { class: "rd-secs" }, c.sections.map((s) => {
      const sb = h("input", { type: "checkbox", onchange: () => { if (!UTH.setDone(BOOK, s.key, sb.checked)) render(); } });
      const pinMark = h("span", { class: "rd-pinmark", title: "Pinned" }, icon("pin"));
      s.row = h("label", { class: "rd-sec" }, sb,
        h("a", { href: "#" + s.el.id, onclick: (e) => { e.preventDefault(); goTo(s.key); } }, s.title), pinMark);
      s.box = sb;
      return s.row;
    }));
    const details = h("details", { class: "rd-chap" },
      h("summary", {}, box, h("span", { class: "rd-ctitle" }, h("small", {}, c.label), c.title), count), items);
    c.box = box; c.count = count; c.details = details;
    return details;
  });
  list.append(...chapterRows);

  function openDrawer() {
    drawer.classList.add("open"); scrim.classList.add("open"); drawer.setAttribute("aria-hidden", "false");
    const current = currentSection && byKey.get(currentSection);
    if (current) {
      current.chapter.details.open = true;
      requestAnimationFrame(() => current.row.scrollIntoView({ block: "center" }));
    }
  }
  function closeDrawer() {
    drawer.classList.remove("open"); scrim.classList.remove("open"); drawer.setAttribute("aria-hidden", "true");
  }
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeDrawer(); });

  /* ---------- actions ---------- */

  function needUnlock() {
    toast("Progress is locked on this browser. Unlock it with your password.", "Unlock", openDrawer);
  }
  function toggle(key) {
    if (!UTH.setDone(BOOK, key, !UTH.isDone(BOOK, key))) needUnlock();
  }
  function pinHere(key) {
    if (!UTH.pin(BOOK, key)) { needUnlock(); return; }
    toast("Pinned: next time this book opens here.");
  }
  function goTo(key) {
    const s = byKey.get(key); if (!s) return;
    closeDrawer();
    history.replaceState(null, "", "#" + s.el.id);
    s.el.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  /* ---------- lock / unlock inside the drawer ---------- */

  let lockShown = null;
  function renderLock() {
    if (lockShown === UTH.unlocked) return;          // keep a half-typed password intact
    lockShown = UTH.unlocked;
    lockArea.replaceChildren();
    if (UTH.unlocked) {
      lockArea.append(h("button", { type: "button", class: "rd-link", onclick: () => { if (confirm("Lock progress on this browser?")) UTH.lock(); } }, "Lock this browser"));
      return;
    }
    const pw = h("input", { type: "password", placeholder: "Password", autocomplete: "current-password" });
    const msg = h("div", { class: "rd-msg" });
    const form = h("form", { class: "rd-form", onsubmit: async (e) => {
      e.preventDefault(); msg.textContent = "Checking…";
      try { await UTH.unlock(pw.value); msg.textContent = ""; } catch (err) { msg.textContent = err.message; }
    } }, pw, h("button", { type: "submit" }, "Unlock"));
    lockArea.append(h("p", {}, "View only. Enter the password to track progress on this browser."), form, msg);
  }

  /* ---------- resume prompt ---------- */

  let toastTimer;
  const toastEl = h("div", { class: "rd-toast", role: "status" });
  document.body.append(toastEl);
  function toast(text, action, onAction, sticky) {
    toastEl.replaceChildren(h("span", {}, text));
    if (action) toastEl.append(h("button", { type: "button", onclick: () => { hideToast(); onAction(); } }, action));
    toastEl.append(h("button", { type: "button", class: "rd-x", title: "Dismiss", onclick: hideToast }, icon("close")));
    toastEl.classList.add("open");
    clearTimeout(toastTimer);
    if (!sticky) toastTimer = setTimeout(hideToast, 4000);
  }
  function hideToast() { toastEl.classList.remove("open"); }

  let resumeOffered = false;
  function offerResume() {
    if (resumeOffered) return;
    const key = UTH.getPin(BOOK);
    const s = key && byKey.get(key);
    if (!s) return;
    resumeOffered = true;
    if (location.hash && location.hash.length > 1) return;   // opened at a specific place already
    toast(`Continue at “${s.title}”`, "Go", () => goTo(key), true);
  }

  /* ---------- current section tracking ---------- */

  let currentSection = null;
  const observer = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) currentSection = e.target.dataset.sec;
  }, { rootMargin: "0px 0px -70% 0px" });
  for (const s of byKey.values()) observer.observe(s.el);

  /* ---------- render ---------- */

  const STATUS_TEXT = { loading: "Loading…", locked: "View only", synced: "Synced", saving: "Saving…", offline: "Offline", error: "Sync error" };
  function render() {
    let done = 0;
    const pinned = UTH.getPin(BOOK);
    for (const s of byKey.values()) {
      const d = UTH.isDone(BOOK, s.key);
      if (d) done++;
      s.el.classList.toggle("rd-is-done", d);
      s.el.classList.toggle("rd-is-pinned", pinned === s.key);
      s.doneBtn.setAttribute("aria-pressed", d); s.pinBtn.setAttribute("aria-pressed", pinned === s.key);
      s.box.checked = d; s.box.disabled = !UTH.unlocked;
      s.row.classList.toggle("pinned", pinned === s.key);
    }
    for (const c of chapters) {
      const n = c.sections.filter((s) => UTH.isDone(BOOK, s.key)).length;
      c.box.checked = n === c.sections.length; c.box.indeterminate = n > 0 && n < c.sections.length; c.box.disabled = !UTH.unlocked;
      c.count.textContent = `${n}/${c.sections.length}`;
      c.details.classList.toggle("complete", n === c.sections.length);
    }
    const pct = Math.round((100 * done) / allKeys.length);
    bar.firstChild.style.width = pct + "%"; bar.setAttribute("aria-valuenow", pct);
    drawerBar.firstChild.style.width = pct + "%";
    fabCount.textContent = pct + "%";
    drawerStats.textContent = `${done} of ${allKeys.length} sections · ${pct}%`;
    syncChip.textContent = STATUS_TEXT[UTH.status] || UTH.status;
    syncChip.className = "rd-chip " + UTH.status;
    syncChip.title = UTH.error || "";
    document.documentElement.classList.toggle("rd-locked", !UTH.unlocked);
    renderLock();
    const s = pinned && byKey.get(pinned);
    resumeArea.replaceChildren(s ? h("button", { type: "button", class: "rd-go", onclick: () => goTo(pinned) }, icon("pin"), h("span", {}, "Continue: ", h("b", {}, s.title))) : "");
    if (UTH.status !== "loading") offerResume();
  }

  UTH.onChange(render);
  render();
})();
