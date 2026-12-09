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
  let D = null, timer = null;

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
  function stop() { clearInterval(timer); timer = null; }

  function home() {
    stop();
    const V = $("#view");
    V.innerHTML = `<div class="hero"><h1>📐 أهلًا يا محمد</h1><p>اختار السؤال، جاوب، والحل بيطلع بعد ${WAIT} ثانية — ما في غش 😉</p></div>
      <div class="grid">
        <button class="card big" id="exam"><b>🎯 ابدأ امتحاني</b><small>اختار عدد الأسئلة من الكتاب كله أو من وحدة</small></button>
        <button class="card" id="mist"><b>❌ أسئلتي الغلط</b><small>${Object.keys(S.mist).length} سؤال</small></button>
        <button class="card" id="rnd"><b>⚡ 10 أسئلة سريعة</b><small>عشوائية من كل الكتاب</small></button>
      </div>
      <div class="sec">🧩 الوحدات والدروس</div><div id="units"></div>`;
    if (!D.qs.length) $("#units").innerHTML = `<div class="empty"><span>⏳</span>الأسئلة رح تنضاف هون قريبًا</div>`;
    D.units.forEach((u) => {
      const qs = qsOf(u.n);
      const box = document.createElement("div");
      box.innerHTML = `<div class="sec" style="color:#fff">الوحدة ${u.n}: ${esc(u.t)} <small style="color:var(--mu)">(${qs.length} سؤال · ${pct(qs)}%)</small></div><div class="grid"></div>`;
      const g = $(".grid", box);
      u.lessons.forEach((L) => {
        const lq = qsOf(u.n, L.n);
        const b = document.createElement("button"); b.className = "card";
        b.innerHTML = `<b>${L.n}) ${esc(L.t)}</b><small>${lq.length} سؤال</small><div class="bar"><i style="width:${pct(lq)}%"></i></div>`;
        b.onclick = () => { if (!lq.length) return toast("⏳ قريبًا"); run(lq, `الوحدة ${u.n} — ${L.t}`, false); };
        g.appendChild(b);
      });
      $("#units").appendChild(box);
    });
    $("#exam").onclick = setup;
    $("#rnd").onclick = () => run(shuffle(D.qs).slice(0, 10), "⚡ أسئلة سريعة", true);
    $("#mist").onclick = () => { const qs = D.qs.filter((q) => S.mist[q.id]); if (!qs.length) return toast("👏 ما عندك أخطاء"); run(shuffle(qs), "❌ أسئلتي الغلط", true); };
  }

  function setup() {
    stop();
    let u = 0, n = 20;
    const V = $("#view");
    const draw = () => {
      const max = qsOf(u).length;
      V.innerHTML = `<button class="back" id="bk">→ رجوع</button><div class="q"><h2 style="margin-top:0">🎯 امتحاني</h2>
        <b>من وين؟</b><div class="chips">${[{ n: 0, t: "الكتاب كله" }, ...D.units].map((x) => `<button class="chip ${x.n === u ? "on" : ""}" data-u="${x.n}">${x.n ? "الوحدة " + x.n : x.t}</button>`).join("")}</div>
        <b>كم سؤال؟</b><div class="chips">${[10, 20, 30, 50, 75, 100].map((k) => `<button class="chip ${k === n ? "on" : ""}" data-n="${k}">${k}</button>`).join("")}</div>
        <div class="small" style="color:var(--mu)">متوفر ${max} سؤال</div><br><button class="btn" id="go">ابدأ ✨</button></div>`;
      $("#bk").onclick = home;
      $$("[data-u]").forEach((b) => b.onclick = () => { u = +b.dataset.u; draw(); });
      $$("[data-n]").forEach((b) => b.onclick = () => { n = +b.dataset.n; draw(); });
      $("#go").onclick = () => { const pool = qsOf(u); if (!pool.length) return toast("⏳ ما في أسئلة لسا"); run(spread(pool, n), "🎯 امتحاني", true); };
    };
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
    let i = 0; const st = list.map(() => ({ pick: null, shown: false, t0: null, order: null }));
    const V = $("#view");
    const draw = () => {
      stop();
      const q = list[i], s = st[i];
      if (!s.order) s.order = shuffle([0, 1, 2, 3]);
      if (s.t0 === null) s.t0 = Date.now();
      V.innerHTML = `<button class="back" id="bk">→ خروج</button>
        <div class="dots">${list.map((_, k) => `<i class="${k === i ? "cur" : st[k].shown ? (st[k].pick === list[k].a ? "ok" : "no") : ""}"></i>`).join("")}</div>
        <div class="q"><div class="qh"><span>${esc(title)} · سؤال ${i + 1} من ${list.length}</span><span class="tag">${esc(q.src || "")}</span></div>
        <div class="qt">${q.q}</div>${q.img ? `<img class="qimg" src="${q.img}" alt="">` : ""}
        <div class="opts">${s.order.map((o, k) => `<button class="opt" data-o="${o}"><span class="l">${"أبجد"[k]}</span><span>${q.o[o]}</span></button>`).join("")}</div>
        <div class="timer" id="tm"><svg class="ring" viewBox="0 0 50 50"><circle class="bg" cx="25" cy="25" r="21"/><circle class="fg" cx="25" cy="25" r="21" stroke-dasharray="132" stroke-dashoffset="0" transform="rotate(-90 25 25)"/></svg><span id="tt"></span></div>
        <div class="sol" id="sol"></div>
        <div class="nav"><button class="btn gh" id="pv" ${i ? "" : "disabled"}>→ السابق</button><button class="btn" id="nx">${i === list.length - 1 ? "إنهاء 🏁" : "التالي ←"}</button></div></div>`;
      math(V);
      $("#bk").onclick = () => { if (confirm("بدك تطلع؟")) home(); };
      $("#pv").onclick = () => { i--; draw(); };
      $("#nx").onclick = () => { if (i < list.length - 1) { i++; draw(); } else finish(); };
      $$(".opt").forEach((b) => b.onclick = () => { if (s.shown) return; s.pick = +b.dataset.o; $$(".opt").forEach((x) => x.classList.toggle("pick", +x.dataset.o === s.pick)); if (left() <= 0) reveal(); });
      if (s.pick !== null) $$(".opt").forEach((x) => x.classList.toggle("pick", +x.dataset.o === s.pick));
      const left = () => Math.max(0, WAIT - Math.floor((Date.now() - s.t0) / 1000));
      const reveal = () => {
        s.shown = true; stop();
        $("#tm").style.display = "none";
        $$(".opt").forEach((x) => { const o = +x.dataset.o; x.classList.remove("pick"); if (o === q.a) x.classList.add("right"); else if (o === s.pick) x.classList.add("wrong"); });
        const good = s.pick === q.a;
        if (s.pick !== null) { S.ans[q.id] = good ? 1 : 0; if (good) delete S.mist[q.id]; else S.mist[q.id] = 1; save(); stat(); }
        const sol = $("#sol");
        sol.innerHTML = `<div class="res">${s.pick === null ? "⏱️ ما اخترت إجابة" : good ? "✅ صح، برافو!" : "❌ غلط"} — الإجابة: ${q.o[q.a]}</div>${q.s ? "<b>الحل:</b><br>" + q.s : ""}`;
        sol.classList.add("on"); math(sol);
      };
      if (s.shown) { reveal(); return; }
      const tick = () => {
        const l = left(); const c = $("#tm .fg"); if (!c) return stop();
        c.style.strokeDashoffset = String(132 * (1 - l / WAIT));
        $("#tt").textContent = l > 0 ? `الحل بيطلع بعد ${l} ثانية — فكّر وحل على الورقة ✍️` : "";
        if (l <= 0) { if (s.pick !== null) reveal(); else { $("#tt").innerHTML = `<button class="btn" id="sh">👁️ أظهر الحل</button>`; $("#sh").onclick = reveal; stop(); } }
      };
      tick(); timer = setInterval(tick, 1000);
    };
    const finish = () => {
      stop();
      const ok = list.filter((q, k) => st[k].pick === q.a).length;
      V.innerHTML = `<div class="q score"><div>${esc(title)}</div><div class="n">${ok} / ${list.length}</div><div>${Math.round(ok / list.length * 100)}%</div><br>
        <button class="btn" id="again">🔁 الغلط مرة ثانية</button> <button class="btn gh" id="hm">🏠 الرئيسية</button></div>`;
      $("#hm").onclick = home;
      $("#again").onclick = () => { const w = list.filter((q, k) => st[k].pick !== q.a); if (!w.length) return toast("🌟 كله صح!"); run(w, "🔁 الغلط", true); };
    };
    draw();
  }
})();
