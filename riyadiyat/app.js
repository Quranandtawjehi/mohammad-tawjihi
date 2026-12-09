(() => {
  const WAIT = 45; // ثواني قبل ظهور الحل
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = (t) => String(t).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  const KEY = "riyadiyat_mz";
  const S = Object.assign({ ans: {}, mist: {} }, JSON.parse(localStorage.getItem(KEY) || "{}"));
  const save = () => localStorage.setItem(KEY, JSON.stringify(S));
  const shuffle = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const toast = (m) => { const t = $("#toast"); t.textContent = m; t.classList.add("on"); clearTimeout(t._t); t._t = setTimeout(() => t.classList.remove("on"), 2200); };
  const math = (el) => { if (window.renderMathInElement) renderMathInElement(el, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }], throwOnError: false }); else setTimeout(() => math(el), 300); };
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const G = !RM && window.gsap ? window.gsap : null;
  if (G && window.ScrollTrigger) G.registerPlugin(ScrollTrigger);
  /* سكرول ناعم (Lenis) مربوط مع GSAP */
  const L = !RM && window.Lenis ? new Lenis({ lerp: 0.09, wheelMultiplier: 1, smoothWheel: true }) : null;
  if (L) { if (G) { if (window.ScrollTrigger) L.on("scroll", ScrollTrigger.update); G.ticker.add((t) => L.raf(t * 1000)); G.ticker.lagSmoothing(0); } else { const f = (t) => { L.raf(t); requestAnimationFrame(f); }; requestAnimationFrame(f); } }
  const toTop = () => (L ? L.scrollTo(0, { immediate: true }) : scrollTo(0, 0));
  const TEACHER = "توليد"; // الأسئلة المولّدة
  let D = null, timer = null, openU = { 1: true };

  /* ---------- تدرّجات SVG مشتركة ---------- */
  document.body.insertAdjacentHTML("afterbegin", `<svg width="0" height="0" style="position:absolute"><defs>
    <linearGradient id="gr1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b5cf6"/><stop offset=".55" stop-color="#ec4899"/><stop offset="1" stop-color="#f59e0b"/></linearGradient>
    <linearGradient id="gr2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient></defs></svg>`);
  const ring = (cls, p, inner, r = 42) => { const C = 2 * Math.PI * r; return `<div class="${cls}"><svg viewBox="0 0 100 100"><circle class="bg" cx="50" cy="50" r="${r}"/><circle class="fg" cx="50" cy="50" r="${r}" stroke-dasharray="${C}" stroke-dashoffset="${C}" data-p="${p}" data-c="${C}"/></svg>${inner}</div>`; };
  const drawRings = (root, delay = 0) => $$("circle.fg[data-p]", root).forEach((c) => {
    const C = +c.dataset.c, off = C * (1 - c.dataset.p / 100);
    if (G) G.to(c, { strokeDashoffset: off, duration: 1.6, delay, ease: "power3.out" }); else c.style.strokeDashoffset = off;
  });
  const countUp = (root) => $$("[data-count]", root).forEach((el) => {
    const end = +el.dataset.count, suf = el.dataset.suf || "";
    if (!G) return (el.textContent = end + suf);
    const o = { v: 0 }; G.to(o, { v: end, duration: 1.4, ease: "power2.out", onUpdate: () => (el.textContent = Math.round(o.v) + suf) });
  });

  /* ---------- الخلفية: رموز رياضية طايرة ---------- */
  (() => {
    const cv = $("#bgfx"), x = cv.getContext("2d"); const sy = ["∫", "π", "√", "Σ", "∞", "θ", "Δ", "dx", "f(x)", "lim", "e", "sin", "∂", "≤", "x²", "log", "λ", "α"];
    let W, H, P = [], mx = 0, my = 0, tx = 0, ty = 0, dpr = 1, last = 0;
    const rs = () => { W = cv.width = innerWidth * dpr; H = cv.height = innerHeight * dpr; const n = Math.min(26, Math.round(innerWidth * innerHeight / 42000));
      P = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H, z: .3 + Math.random() * .9, s: sy[(Math.random() * sy.length) | 0], r: Math.random() * 6.28, vr: (Math.random() - .5) * .004, vy: -(.15 + Math.random() * .35) })); };
    addEventListener("resize", rs); rs();
    addEventListener("pointermove", (e) => { mx = (e.clientX / innerWidth - .5); my = (e.clientY / innerHeight - .5); });
    const loop = (now = 0) => {
      if (document.documentElement.classList.contains("has3d")) return x.clearRect(0, 0, W, H);
      if (!RM) requestAnimationFrame(loop);
      if (document.hidden || now - last < 32) return; last = now;
      tx += (mx - tx) * .06; ty += (my - ty) * .06;
      x.clearRect(0, 0, W, H); const light = document.documentElement.dataset.theme === "light";
      P.forEach((p) => { p.y += p.vy * p.z * 2; p.r += p.vr; if (p.y < -60) { p.y = H + 60; p.x = Math.random() * W; }
        x.save(); x.translate(p.x - tx * 40 * p.z, p.y - ty * 40 * p.z); x.rotate(p.r);
        x.font = `${(16 + p.z * 26) * dpr}px "Readex Pro",serif`; x.fillStyle = light ? `rgba(90,60,200,${.05 + p.z * .08})` : `rgba(255,240,255,${.06 + p.z * .1})`;
        x.textAlign = "center"; x.fillText(p.s, 0, 0); x.restore(); });
    }; loop();
  })();

  /* ---------- كونفيتي ---------- */
  const confetti = (n = 140) => {
    if (RM) return; const cv = $("#confetti"), x = cv.getContext("2d"), d = Math.min(2, devicePixelRatio || 1);
    cv.width = innerWidth * d; cv.height = innerHeight * d; const cols = ["#8b5cf6", "#ec4899", "#f59e0b", "#22d3ee", "#10e0a0", "#fff"];
    const ps = Array.from({ length: n }, () => ({ x: cv.width / 2 + (Math.random() - .5) * 120 * d, y: cv.height * .55, vx: (Math.random() - .5) * 22 * d, vy: -(8 + Math.random() * 16) * d, w: (6 + Math.random() * 7) * d, h: (8 + Math.random() * 10) * d, r: Math.random() * 6, vr: (Math.random() - .5) * .4, c: cols[(Math.random() * cols.length) | 0], t: 0 }));
    let f = 0; const step = () => { x.clearRect(0, 0, cv.width, cv.height); f++;
      ps.forEach((p) => { p.vy += .45 * d; p.vx *= .985; p.x += p.vx; p.y += p.vy; p.r += p.vr; x.save(); x.translate(p.x, p.y); x.rotate(p.r); x.fillStyle = p.c; x.globalAlpha = Math.max(0, 1 - f / 150); x.fillRect(-p.w / 2, -p.h / 2, p.w, p.h * Math.abs(Math.cos(f * .1 + p.r))); x.restore(); });
      if (f < 150) requestAnimationFrame(step); else x.clearRect(0, 0, cv.width, cv.height); }; step();
  };

  /* ---------- تأثيرات تفاعلية ---------- */
  document.addEventListener("pointerdown", (e) => { const b = e.target.closest(".btn,.chip,.opt,.act"); if (!b || RM) return;
    const r = b.getBoundingClientRect(), s = Math.max(r.width, r.height), sp = document.createElement("span"); sp.className = "ripple";
    sp.style.cssText = `width:${s}px;height:${s}px;left:${e.clientX - r.left - s / 2}px;top:${e.clientY - r.top - s / 2}px`; b.appendChild(sp); setTimeout(() => sp.remove(), 650); });
  const tilt3 = (els, max) => { if (!G || matchMedia("(hover:none)").matches) return; els.forEach((el) => {
    el.addEventListener("pointermove", (e) => { const r = el.getBoundingClientRect(), px = (e.clientX - r.left) / r.width - .5, py = (e.clientY - r.top) / r.height - .5;
      G.to(el, { rotateY: px * max, rotateX: -py * max, transformPerspective: 1000, duration: .5, ease: "power2.out" }); });
    el.addEventListener("pointerleave", () => G.to(el, { rotateX: 0, rotateY: 0, duration: .9, ease: "elastic.out(1,.5)" })); }); };
  const tilt = (root) => { tilt3($$(".hero,.uh", root), 8); tilt3($$(".q", root), 4); if (!G || matchMedia("(hover:none)").matches) return; $$(".act", root).forEach((el) => {
    el.addEventListener("pointermove", (e) => { const r = el.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
      el.style.setProperty("--mx", px * 100 + "%"); el.style.setProperty("--my", py * 100 + "%");
      G.to(el, { rotateY: (px - .5) * 14, rotateX: (.5 - py) * 14, transformPerspective: 700, duration: .4, ease: "power2.out" }); G.to($(".ic", el), { x: (px - .5) * 18, y: (py - .5) * 18, duration: .4 }); });
    el.addEventListener("pointerleave", () => { G.to(el, { rotateX: 0, rotateY: 0, duration: .7, ease: "elastic.out(1,.5)" }); G.to($(".ic", el), { x: 0, y: 0, duration: .7, ease: "elastic.out(1,.5)" }); }); }); };

  /* ---------- انتقال بين الشاشات ---------- */
  const V = $("#view");
  const screen = (html) => { if (window.ScrollTrigger) ScrollTrigger.getAll().forEach((t) => t.kill()); V.innerHTML = html; toTop(); if (window.bg3dStage) bg3dStage(false); else window.__stage = false; if (G) G.fromTo(V, { rotateX: 14, z: -260, opacity: 0, transformPerspective: 1400, transformOrigin: "50% 20%" }, { rotateX: 0, z: 0, opacity: 1, duration: .9, ease: "expo.out", clearProps: "transform,opacity" }); };

  /* ---------- الثيم ---------- */
  $("#themeBtn").onclick = () => { const h = document.documentElement, n = h.dataset.theme === "light" ? "dark" : "light";
    const go = () => { h.dataset.theme = n; localStorage.setItem("riyadiyat_theme", n); $('meta[name="theme-color"]').content = n === "light" ? "#fdf2ff" : "#1d0b45"; };
    if (document.startViewTransition && !RM) document.startViewTransition(go); else go();
    if (G) G.fromTo("#themeBtn", { rotate: 0 }, { rotate: 360, duration: .7, ease: "back.out(2)" }); };

  if (G) G.from(".top", { y: -80, opacity: 0, duration: .9, ease: "expo.out" });

  fetch("data.json?v=" + Date.now()).then((r) => r.json()).then((d) => {
    D = d; D.qs.forEach((q, i) => { q.id = q.id || "q" + i; });
    stat(); home();
  });
  $("#homeBtn").onclick = () => home();
  function stat() {
    const n = D.qs.length, done = D.qs.filter((q) => S.ans[q.id] !== undefined).length, ok = D.qs.filter((q) => S.ans[q.id] === 1).length;
    $("#stat").textContent = `${n} سؤال · حلّيت ${done} · صح ${ok}`;
  }
  const qsOf = (u, l) => D.qs.filter((q) => (!u || q.u === u) && (!l || q.l === l));
  const pct = (qs) => qs.length ? Math.round(qs.filter((q) => S.ans[q.id] === 1).length / qs.length * 100) : 0;
  const doneOf = (qs) => qs.filter((q) => S.ans[q.id] !== undefined).length;
  function stop() { clearInterval(timer); timer = null; }
  const greet = () => { const h = new Date().getHours(); return h < 5 ? "سهران يا بطل 🌙" : h < 12 ? "صباح الخير ☀️" : h < 17 ? "يسعد نهارك 🌤️" : "مساء الخير 🌆"; };

  function home() {
    stop();
    const all = D.qs, done = doneOf(all), ok = all.filter((q) => S.ans[q.id] === 1).length, acc = done ? Math.round(ok / done * 100) : 0, mistN = Object.keys(S.mist).length;
    const prog = Math.round(done / all.length * 100);
    screen(`<div class="stage"><span class="hint">⌄</span></div><section class="hero glass">
        <div class="ht"><div class="hi">${greet()}</div>
          <h1><span class="w">أهلًا</span> <span class="w">يا</span> <span class="w gt">محمد</span> <span class="w">📐</span></h1>
          <p>جاوب، والحل بيطلع بعد <b>${WAIT}</b> ثانية — فكّر على الورقة أول ✍️</p>
          <div class="stats"><span class="st">✅ حلّيت <b data-count="${done}">0</b></span><span class="st">🎯 دقّتك <b data-count="${acc}" data-suf="%">0</b></span><span class="st">❌ أخطاء <b data-count="${mistN}">0</b></span></div></div>
        ${ring("bigring", prog, `<div class="c"><div><b data-count="${prog}" data-suf="%">0</b><small>من الكتاب</small></div></div>`)}
      </section>
      <div class="acts">
        <button class="act a1" id="exam"><span class="shine"></span><span class="ic">🎯</span><b>ابدأ امتحاني</b><small>من الكتاب كله أو من وحدة، وإنت بتختار العدد</small></button>
        <button class="act a2" id="mist"><span class="ic">🔥</span><b>أسئلتي الغلط</b><small>${mistN} سؤال بستنّاك</small></button>
        <button class="act a3" id="rnd"><span class="ic">⚡</span><b>10 سريعة</b><small>عشوائية من كل الكتاب</small></button>
      </div>
      <div class="sec">🧩 الوحدات والدروس</div><div id="units"></div>`);
    if (!D.qs.length) $("#units").innerHTML = `<div class="empty"><span>⏳</span>الأسئلة رح تنضاف هون قريبًا</div>`;
    D.units.forEach((u) => {
      const qs = qsOf(u.n), box = document.createElement("section");
      box.className = `unit glass u${((u.n - 1) % 4) + 1}` + (openU[u.n] ? " open" : "");
      box.innerHTML = `<button class="uh"><span class="num">${u.n}</span>${ring("mring", pct(qs), `<b>${pct(qs)}%</b>`)}
        <span class="ut"><small>الوحدة ${u.n}</small><b>${esc(u.t)}</b><span>${u.lessons.filter((L) => L.n !== 9).length} دروس + اختبار · ${qs.length} سؤال · حلّيت ${doneOf(qs)}</span></span><span class="chev">⌄</span></button>
        <div class="lessons"><div></div></div>`;
      const g = $(".lessons>div", box);
      u.lessons.forEach((L) => {
        const lq = qsOf(u.n, L.n), p = pct(lq);
        const b = document.createElement("button"); b.className = "lsn";
        b.innerHTML = `<span class="k">${L.n === 9 ? "🏁" : L.n}</span><span class="lt"><b>${esc(L.t)}</b><span class="pb"><i data-w="${p}"></i></span></span><span class="pc"><b>${p}%</b>${lq.length} سؤال</span><span class="go">‹</span>`;
        b.onclick = () => { if (!lq.length) return toast("⏳ قريبًا"); run(lq, `الوحدة ${u.n} — ${L.t}`, false); };
        g.appendChild(b);
      });
      $(".uh", box).onclick = () => { openU[u.n] = !openU[u.n]; box.classList.toggle("open"); if (openU[u.n]) { bars(box); if (G) G.from($$(".lsn", box), { rotateX: -90, opacity: 0, transformPerspective: 800, transformOrigin: "50% 0%", stagger: .07, duration: .7, ease: "back.out(1.4)", delay: .05 }); } };
      $("#units").appendChild(box);
    });
    const bars = (r) => $$(".pb i", r).forEach((i) => setTimeout(() => (i.style.width = i.dataset.w + "%"), 80));
    $$(".unit.open").forEach(bars);
    if (G) {
      const tl = G.timeline({ defaults: { ease: "expo.out" } });
      tl.from(".hero", { rotateY: -35, rotateX: 15, z: -300, opacity: 0, transformPerspective: 1200, duration: 1.3 })
        .from(".hero .hi", { y: 14, opacity: 0, duration: .6 }, "-=.7")
        .from(".hero .w", { y: 50, opacity: 0, rotate: 8, stagger: .08, duration: .9, ease: "back.out(1.8)" }, "-=.55")
        .from(".hero p", { y: 14, opacity: 0, duration: .6 }, "-=.6")
        .from(".st", { y: 20, opacity: 0, scale: .8, stagger: .07, duration: .6, ease: "back.out(2)" }, "-=.45")
        .from(".hero .bigring", { scale: 0, rotateY: 540, opacity: 0, transformPerspective: 600, duration: 1.4, ease: "expo.out" }, "-=1")
        .from(".act", { y: 80, z: -200, opacity: 0, rotateX: -70, rotateY: 20, transformPerspective: 700, transformOrigin: "50% 100%", stagger: .12, duration: 1.1 }, "-=.8")
        .from(".act .ic", { scale: 0, rotateY: 360, stagger: .1, duration: 1, ease: "back.out(2)" }, "-=.7")
        .from(".sec", { x: 40, opacity: 0, duration: .6 }, "-=.5");
      G.to(".act .ic", { y: -6, rotateY: 25, duration: 1.8, ease: "sine.inOut", yoyo: true, repeat: -1, stagger: .3, delay: 2 });
      $$(".unit").forEach((el) => G.from(el, { y: 90, z: -220, rotateX: -55, opacity: 0, transformPerspective: 1000, transformOrigin: "50% 0%", duration: 1.2, ease: "expo.out", scrollTrigger: { trigger: el, start: "top 92%", once: true } }));
    }
    countUp(V); drawRings(V, .5); tilt(V); if (window.bg3dStage) bg3dStage(true); else window.__stage = true;
    $("#exam").onclick = setup;
    $("#rnd").onclick = () => run(shuffle(D.qs).slice(0, 10), "⚡ أسئلة سريعة", true);
    $("#mist").onclick = () => { const qs = D.qs.filter((q) => S.mist[q.id]); if (!qs.length) return toast("👏 ما عندك أخطاء"); run(shuffle(qs), "🔥 أسئلتي الغلط", true); };
  }

  function setup() {
    stop();
    let u = 0, n = 20, first = true;
    const draw = () => {
      const max = qsOf(u).length;
      const html = `<button class="back" id="bk">→ رجوع</button><div class="glass setup"><h2>🎯 امتحاني</h2><div style="color:var(--mu)">جهّز امتحانك على كيفك</div>
        <div class="lb">من وين؟</div><div class="chips">${[{ n: 0, t: "📚 الكتاب كله" }, ...D.units].map((x) => `<button class="chip ${x.n === u ? "on" : ""}" data-u="${x.n}">${x.n ? "الوحدة " + x.n : x.t}</button>`).join("")}</div>
        <div class="lb">كم سؤال؟</div><div class="chips">${[10, 20, 30, 50, 75, 100].map((k) => `<button class="chip ${k === n ? "on" : ""}" data-n="${k}">${k}</button>`).join("")}</div>
        <div class="avail">متوفر <b>${max}</b> سؤال</div><button class="btn xl" id="go">ابدأ الامتحان ✨</button></div>`;
      if (first) screen(html); else V.innerHTML = html;
      if (G && first) G.timeline({ defaults: { ease: "expo.out" } }).from(".setup", { rotateX: -30, z: -200, opacity: 0, transformPerspective: 1000, duration: 1 }).from(".setup .chip", { rotateY: 180, scale: .4, opacity: 0, transformPerspective: 600, stagger: .03, duration: .5, ease: "back.out(2)", clearProps: "transform,opacity" }, "-=.5").from("#go", { y: 20, opacity: 0, duration: .5 }, "-=.3");
      first = false;
      $("#bk").onclick = home;
      $$("[data-u]").forEach((b) => b.onclick = () => { u = +b.dataset.u; draw(); pulse(`[data-u="${u}"]`); });
      $$("[data-n]").forEach((b) => b.onclick = () => { n = +b.dataset.n; draw(); pulse(`[data-n="${n}"]`); });
      $("#go").onclick = () => { const pool = qsOf(u); if (!pool.length) return toast("⏳ ما في أسئلة لسا"); run(spread(pool, n), "🎯 امتحاني", true); };
    };
    const pulse = (s) => G && G.fromTo(s, { scale: .85 }, { scale: 1, duration: .6, ease: "elastic.out(1.2,.4)", clearProps: "transform" });
    draw();
  }
  function spread(pool, n) {
    const g = {}; pool.forEach((q) => (g[q.u + "-" + q.l] = g[q.u + "-" + q.l] || []).push(q));
    const ks = Object.keys(g).map((k) => shuffle(g[k])); const out = [];
    while (out.length < Math.min(n, pool.length)) ks.forEach((a) => { if (a.length && out.length < n) out.push(a.pop()); });
    return shuffle(out);
  }

  function run(list, title, isExam) {
    stop();
    let i = 0, dir = 1; const st = list.map(() => ({ pick: null, shown: false, t0: null, order: null }));
    const draw = () => {
      stop();
      const q = list[i], s = st[i];
      if (!s.order) s.order = shuffle([0, 1, 2, 3]);
      if (s.t0 === null) s.t0 = Date.now();
      const short = q.o.every((o) => String(o).replace(/\$[^$]*\$/g, "xxxxx").length < 34);
      const tag = q.src === TEACHER ? `<span class="tag tch">✍️ أسئلة الأستاذ محمد الجنايني</span>` : q.src ? `<span class="tag">📖 ${esc(q.src)}</span>` : "";
      screen(`<div class="qtop"><button class="back" id="bk">→ خروج</button><div class="qcount">${i + 1} <span>/ ${list.length}</span></div></div>
        ${list.length <= 30 ? `<div class="seg">${list.map((_, k) => `<i class="${k === i ? "cur" : st[k].shown ? (st[k].pick === list[k].a ? "ok" : "no") : ""}"></i>`).join("")}</div>`
          : `<div class="pline"><i style="width:${(i + 1) / list.length * 100}%"></i></div><div class="pinfo"><span>✅ <b>${st.filter((x, k) => x.shown && x.pick === list[k].a).length}</b></span><span>❌ <b>${st.filter((x, k) => x.shown && x.pick !== null && x.pick !== list[k].a).length}</b></span></div>`}
        <div class="q glass" id="qc"><div class="qh"><span>${esc(title)}</span>${tag}</div>
        <div class="qt">${q.q}</div>${q.img ? `<img class="qimg" src="${q.img}" alt="">` : ""}
        <div class="opts ${short ? "two" : ""}">${s.order.map((o, k) => `<button class="opt" data-o="${o}"><span class="l"><span>${"أبجد"[k]}</span></span><span>${q.o[o]}</span></button>`).join("")}</div>
        <div class="timer" id="tm"><div class="ring" id="rg"><svg viewBox="0 0 50 50"><circle class="bg" cx="25" cy="25" r="21"/><circle class="fg" cx="25" cy="25" r="21" stroke-dasharray="132" stroke-dashoffset="0"/></svg><b id="tn"></b></div><div class="tx" id="tt"></div></div>
        <div class="sol" id="sol"></div>
        <div class="nav"><button class="btn gh" id="pv" ${i ? "" : "disabled"}>→ السابق</button><button class="btn" id="nx">${i === list.length - 1 ? "إنهاء 🏁" : "التالي ←"}</button></div></div>`);
      math(V);
      if (G) G.timeline({ defaults: { ease: "expo.out" } })
        .from("#qc", { x: -120 * dir, z: -300, opacity: 0, rotateY: 75 * dir, transformPerspective: 1200, duration: 1 })
        .from(".qt", { y: 16, opacity: 0, duration: .5 }, "-=.45")
        .from(".opt", { rotateX: -90, opacity: 0, transformPerspective: 800, transformOrigin: "50% 0%", stagger: .08, duration: .7, ease: "power3.out", clearProps: "transform,opacity" }, "-=.5")
        .from("#tm, .nav", { y: 16, opacity: 0, stagger: .08, duration: .5 }, "-=.3")
        .from(".seg i.cur", { scaleX: 0, duration: .6, ease: "power3.out" }, 0);
      $("#bk").onclick = () => { if (confirm("بدك تطلع؟")) home(); };
      $("#pv").onclick = () => { i--; dir = -1; draw(); };
      $("#nx").onclick = () => { if (i < list.length - 1) { i++; dir = 1; draw(); } else finish(); };
      $$(".opt").forEach((b) => b.onclick = () => { if (s.shown) return; s.pick = +b.dataset.o; $$(".opt").forEach((x) => x.classList.toggle("pick", +x.dataset.o === s.pick));
        if (G) G.fromTo(b, { scale: .96 }, { scale: 1, duration: .5, ease: "elastic.out(1.2,.4)", clearProps: "transform" }); if (left() <= 0) reveal(true); });
      if (s.pick !== null) $$(".opt").forEach((x) => x.classList.toggle("pick", +x.dataset.o === s.pick));
      const left = () => Math.max(0, WAIT - Math.floor((Date.now() - s.t0) / 1000));
      const reveal = (fresh) => {
        s.shown = true; stop();
        $("#tm").style.display = "none";
        $$(".opt").forEach((x) => { const o = +x.dataset.o; x.classList.remove("pick"); if (o === q.a) x.classList.add("right"); else if (o === s.pick) x.classList.add("wrong"); else x.classList.add("dim"); });
        const good = s.pick === q.a;
        if (s.pick !== null && fresh) { S.ans[q.id] = good ? 1 : 0; if (good) delete S.mist[q.id]; else S.mist[q.id] = 1; save(); stat(); }
        const sol = $("#sol");
        sol.className = "sol on " + (s.pick === null ? "" : good ? "good" : "bad");
        sol.innerHTML = `<div class="res"><span class="em">${s.pick === null ? "⏱️" : good ? "🎉" : "💡"}</span>${s.pick === null ? "ما اخترت إجابة" : good ? "صح، برافو عليك!" : "غلط — بس هيك بنتعلّم"}</div><div>الإجابة: <b>${q.o[q.a]}</b></div>${q.s ? `<span class="sl">الحل:</span><br>${q.s}` : ""}`;
        math(sol);
        if (!fresh) return;
        if (good) confetti(90); if (window.bg3dPulse) bg3dPulse(s.pick === null ? "" : good ? "good" : "bad");
        if (G) {
          G.from(sol, { y: 30, opacity: 0, height: 0, duration: .7, ease: "expo.out" });
          G.from(".res .em", { scale: 0, rotateY: 720, duration: 1.2, ease: "expo.out", delay: .1 });
          G.fromTo(".opt.right", { rotateX: 0 }, { rotateX: 360, transformPerspective: 700, duration: 1.1, ease: "power3.inOut", clearProps: "transform" });
          if (s.pick !== null && !good) { const w = $(".opt.wrong"); w.classList.add("shake"); }
          setTimeout(() => { const r = sol.getBoundingClientRect(); if (r.bottom > innerHeight) L ? L.scrollTo(sol, { offset: -90, duration: 1.1 }) : sol.scrollIntoView({ behavior: "smooth", block: "nearest" }); }, 250);
        }
      };
      if (s.shown) { reveal(false); return; }
      const tick = () => {
        const l = left(); const c = $("#tm .fg"); if (!c) return stop();
        c.style.strokeDashoffset = String(132 * (1 - l / WAIT));
        $("#tn").textContent = l; $("#rg").classList.toggle("low", l <= 10);
        $("#tt").innerHTML = l > 0 ? `الحل بيطلع بعد <b>${l}</b> ثانية<br>فكّر وحل على الورقة ✍️` : "";
        if (l <= 0) { if (s.pick !== null) reveal(true); else { $("#tn").textContent = "✓"; $("#tt").innerHTML = `<button class="btn" id="sh">👁️ أظهر الحل</button>`; $("#sh").onclick = () => reveal(true); if (G) G.from("#sh", { scale: 0, duration: .6, ease: "back.out(2)" }); stop(); } }
      };
      tick(); timer = setInterval(tick, 1000);
    };
    const finish = () => {
      stop();
      const ok = list.filter((q, k) => st[k].pick === q.a).length, p = Math.round(ok / list.length * 100);
      const [emo, msg] = p >= 90 ? ["🏆", "أسطورة! ما شاء الله"] : p >= 75 ? ["🌟", "ممتاز، كمّل هيك"] : p >= 50 ? ["💪", "منيح، بدها شوية تركيز"] : ["📚", "ولا يهمك، راجع الغلط وارجع"];
      screen(`<div class="glass q score"><div class="ttl">${esc(title)}</div>
        ${ring("bigring", p, `<div class="c"><div><b data-count="${p}" data-suf="%">0</b><small>${ok} من ${list.length}</small></div></div>`)}
        <span class="emo">${emo}</span><h2>${msg}</h2>
        <div class="kp"><span class="st">✅ صح <b data-count="${ok}">0</b></span><span class="st">❌ غلط <b data-count="${list.length - ok}">0</b></span></div>
        <div class="row"><button class="btn" id="again">🔁 الغلط مرة ثانية</button><button class="btn gh" id="hm">🏠 الرئيسية</button></div></div>`);
      if (G) G.timeline({ defaults: { ease: "expo.out" } }).from(".score", { rotateY: -90, z: -300, opacity: 0, transformPerspective: 1200, duration: 1.1 }).from(".score .bigring", { scale: 0, rotateY: 720, rotateX: 30, transformPerspective: 700, duration: 1.6, ease: "expo.out" }, "-=.6")
        .from(".emo", { y: -80, rotateY: 360, scale: 0, duration: 1.2, ease: "bounce.out" }, "-=.9").from(".score h2, .kp .st, .row .btn", { y: 24, opacity: 0, stagger: .08, duration: .6 }, "-=.6");
      countUp(V); drawRings(V, .4); if (p >= 80) setTimeout(() => confetti(220), 600); if (window.bg3dPulse) bg3dPulse(p >= 60 ? "good" : "");
      $("#hm").onclick = home;
      $("#again").onclick = () => { const w = list.filter((q, k) => st[k].pick !== q.a); if (!w.length) return toast("🌟 كله صح!"); run(w, "🔁 الغلط", true); };
    };
    draw();
  }
})();
