// خلفية ثلاثية الأبعاد: صورة متموّجة + أشكال وأرقام طايرة + كاميرا بتتحرك مع الماوس/ميلان الجوال/السكرول
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js";

const RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
const cv = document.getElementById("bg3d");
let R;
try { R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: "high-performance" }); }
catch (e) { cv.remove(); throw e; }
document.documentElement.classList.add("has3d");
const mobile = matchMedia("(hover:none)").matches;
R.setPixelRatio(Math.min(mobile ? 1.25 : 1.5, devicePixelRatio || 1));
R.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.fog = new THREE.Fog(0x1d0b45, 30, 70);
const cam = new THREE.PerspectiveCamera(55, 1, 0.1, 200);
cam.position.set(0, 0, 18);

/* ---------- الصورة الخلفية (لوح متموّج) ---------- */
const DEPTH = -26;
const plane = new THREE.PlaneGeometry(1, 1, 96, 64);
const uni = { uTex: { value: null }, uT: { value: 0 }, uMouse: { value: new THREE.Vector2() }, uDim: { value: 0.0 }, uAspect: { value: new THREE.Vector2(1, 1) } };
const mat = new THREE.ShaderMaterial({
  uniforms: uni,
  vertexShader: `
    uniform float uT; uniform vec2 uMouse; varying vec2 vUv; varying float vZ;
    void main(){
      vUv = uv; vec3 p = position;
      float w = sin(p.x*6.0 + uT*0.6)*0.012 + cos(p.y*5.0 + uT*0.45)*0.012;
      float d = distance(uv, uMouse*0.5+0.5); w += exp(-d*d*18.0)*0.025;
      p.z += w; vZ = w;
      gl_Position = projectionMatrix * modelViewMatrix * vec4(p,1.0);
    }`,
  fragmentShader: `
    uniform sampler2D uTex; uniform float uDim; uniform vec2 uAspect; varying vec2 vUv; varying float vZ;
    void main(){
      vec2 uv = (vUv - 0.5) * uAspect + 0.5;
      vec3 c = texture2D(uTex, uv).rgb;
      c *= 1.0 + vZ*6.0;                       // ظل خفيف حسب الموج
      float v = smoothstep(0.95, 0.25, distance(vUv, vec2(0.5)));
      c = mix(c*0.55, c, v);                   // تعتيم الأطراف
      c = mix(c, c*vec3(0.55,0.45,0.75), uDim); // تعتيم عشان الكتابة تبين
      gl_FragColor = vec4(c, 1.0);
    }`,
});
const bg = new THREE.Mesh(plane, mat);
bg.position.z = DEPTH;
scene.add(bg);

function placeholder() { // لحد ما توصل الصورة: لوحة غروب مرسومة
  const c = document.createElement("canvas"); c.width = 1024; c.height = 640; const x = c.getContext("2d");
  const g = x.createLinearGradient(0, 0, 1024, 640); g.addColorStop(0, "#2a0f5e"); g.addColorStop(.45, "#6d1a7a"); g.addColorStop(.75, "#b02a5b"); g.addColorStop(1, "#e0702a");
  x.fillStyle = g; x.fillRect(0, 0, 1024, 640);
  [["#8b5cf6", 220, 160, 360], ["#f43f5e", 820, 520, 380], ["#f59e0b", 640, 260, 260], ["#06b6d4", 120, 560, 260]].forEach(([col, X, Y, r]) => {
    const rg = x.createRadialGradient(X, Y, 0, X, Y, r); rg.addColorStop(0, col + "cc"); rg.addColorStop(1, col + "00"); x.fillStyle = rg; x.fillRect(0, 0, 1024, 640); });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
let texAspect = 1024 / 640;
uni.uTex.value = placeholder();

/* ---------- صور محمد ونوراس: عمودية، بتظهر وبتختفي بالتناوب 3D ---------- */
const PZ = -9;
const pGeo = new THREE.PlaneGeometry(1, 1, 60, 80);
const NOISE = `
  float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
  float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
    return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
  float fbm(vec2 p){ return n2(p)*0.55 + n2(p*2.3)*0.3 + n2(p*5.1)*0.15; }`;
const mkPortrait = (src) => {
  const u = { uTex: { value: null }, uP: { value: 0 }, uT: { value: 0 }, uLight: { value: 0 }, uOp: { value: window.__stage === false ? 0.22 : 1 } };
  new THREE.TextureLoader().load(src, (t) => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; u.uTex.value = t; });
  const m = new THREE.Mesh(pGeo, new THREE.ShaderMaterial({
    uniforms: u, transparent: true, depthWrite: false,
    vertexShader: `uniform float uT; uniform float uP; varying vec2 vUv;
      void main(){ vUv = uv; vec3 p = position;
        vec2 c = (uv - vec2(0.5, 0.55)) * vec2(1.7, 1.0);
        p.z += (1.0 - smoothstep(0.0, 0.75, length(c))) * 0.12;          // بروز الجسم والوجه = عمق
        p.z += sin(uv.y*7.0 + uT*0.8) * 0.006 + (1.0-uP) * sin(uv.x*10.0 + uT*3.0) * 0.04;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0); }`,
    fragmentShader: NOISE + `
      uniform sampler2D uTex; uniform float uP; uniform float uLight; uniform float uOp; varying vec2 vUv;
      void main(){
        vec4 tc = texture2D(uTex, vUv);
        float n = fbm(vUv * 5.0 + vec2(0.0, vUv.y * 2.0));
        float e = uP * 1.25 - 0.12;
        float a = smoothstep(e, e - 0.06, n);                              // بتظهر شوي شوي
        float glow = smoothstep(e - 0.12, e - 0.03, n) * smoothstep(e + 0.02, e - 0.03, n);
        float f = smoothstep(0.0, 0.1, vUv.x) * smoothstep(1.0, 0.9, vUv.x) * smoothstep(0.0, 0.14, vUv.y) * smoothstep(1.0, 0.9, vUv.y);
        vec3 col = tc.rgb * mix(0.82, 1.0, uLight);
        col = mix(col, vec3(1.0, 0.55, 0.85), glow * 0.9) + glow * vec3(0.9, 0.5, 0.1) * 0.6;
        gl_FragColor = vec4(col, (a + glow) * f * step(0.001, tc.a + 0.001) * uOp * (u_has()));
      }`.replace("(u_has())", "1.0"),
  }));
  m.userData.u = u; m.renderOrder = 2; m.visible = false; scene.add(m); return m;
};
const portraits = [mkPortrait("p_mohammad.jpg?v=1"), mkPortrait("p_nawras.jpg?v=1")];
let pSize = { w: 6, h: 8, x: 0, y: 0 }, upp = 0.03;
window.bg3dStage = (on) => { window.__stage = on; portraits.forEach((m) => window.gsap ? window.gsap.to(m.userData.u.uOp, { value: on ? 1 : 0.22, duration: 1 }) : (m.userData.u.uOp.value = on ? 1 : 0.22)); };
const BASE = [0.2, -0.2]; // كل صورة مايلة شوي باتجاه الثانية
function playPortraits() {
  const G = window.gsap;
  portraits.forEach((m, i) => { m.rotation.y = BASE[i]; });
  if (!G) { portraits.forEach((m) => { m.visible = true; m.userData.u.uP.value = 1; }); return; }
  const tl = G.timeline({ repeat: -1, delay: 1.0 });
  tl.set(portraits, { visible: true });
  portraits.forEach((m, i) => {
    const u = m.userData.u, side = i ? 1 : -1;
    tl.fromTo(u.uP, { value: 0 }, { value: 1, duration: 3, ease: "power2.inOut" }, i ? 1.4 : 0)
      .fromTo(m.rotation, { y: BASE[i] - side * 0.9, x: 0.2 }, { y: BASE[i], x: 0, duration: 3.2, ease: "expo.out" }, "<")
      .fromTo(m.position, { z: PZ - 9 }, { z: PZ, duration: 3.2, ease: "expo.out" }, "<");
  });
  portraits.forEach((m, i) => tl.to(m.rotation, { y: BASE[i] + (i ? -0.1 : 0.1), duration: 3, ease: "sine.inOut", yoyo: true, repeat: 3 }, 4.6));
  portraits.forEach((m, i) => {
    const u = m.userData.u, side = i ? 1 : -1;
    tl.to(u.uP, { value: 0, duration: 2.4, ease: "power2.in" }, 17 + i * 0.6)
      .to(m.rotation, { y: BASE[i] + side * 0.8, x: -0.1, duration: 2.4, ease: "power2.in" }, "<")
      .to(m.position, { z: PZ + 3, duration: 2.4, ease: "power2.in" }, "<");
  });
  tl.set(portraits, { visible: false }, 20.2).to({}, { duration: 0.6 });
}
playPortraits();

/* ---------- إضاءة ---------- */
scene.add(new THREE.AmbientLight(0xffffff, 0.55));
const l1 = new THREE.PointLight(0xec4899, 220, 60); l1.position.set(-10, 8, 10); scene.add(l1);
const l2 = new THREE.PointLight(0x22d3ee, 180, 60); l2.position.set(12, -6, 8); scene.add(l2);
const l3 = new THREE.DirectionalLight(0xfff1d6, 1.4); l3.position.set(3, 10, 12); scene.add(l3);

/* ---------- أشكال ثلاثية الأبعاد ---------- */
const COLS = [0x8b5cf6, 0xec4899, 0xf59e0b, 0x22d3ee, 0x10e0a0];
const GEOS = [
  new THREE.TorusGeometry(1, 0.38, 24, 64),
  new THREE.IcosahedronGeometry(1.1, 0),
  new THREE.OctahedronGeometry(1.1, 0),
  new THREE.TorusKnotGeometry(0.8, 0.26, 96, 14),
  new THREE.DodecahedronGeometry(1, 0),
  new THREE.ConeGeometry(0.9, 1.6, 4),
  new THREE.SphereGeometry(0.8, 32, 20),
];
const objs = [];
const N = mobile ? 9 : 14;
for (let i = 0; i < N; i++) {
  const geo = GEOS[i % GEOS.length], wire = i % 4 === 3;
  const m = wire
    ? new THREE.MeshBasicMaterial({ color: COLS[i % COLS.length], wireframe: true, transparent: true, opacity: 0.55 })
    : new THREE.MeshStandardMaterial({ color: COLS[i % COLS.length], metalness: 0.55, roughness: 0.22, flatShading: i % 3 === 1, emissive: COLS[i % COLS.length], emissiveIntensity: 0.12 });
  const o = new THREE.Mesh(geo, m);
  const z = -4 - Math.random() * 16;
  o.position.set((Math.random() - 0.5) * 30, (Math.random() - 0.5) * 22, z);
  const s = 0.5 + Math.random() * 0.9; o.scale.setScalar(s);
  o.userData = { ry: (Math.random() - 0.5) * 0.6, rx: (Math.random() - 0.5) * 0.5, fy: Math.random() * 6.28, amp: 0.4 + Math.random() * 0.8, y0: o.position.y };
  scene.add(o); objs.push(o);
}

/* ---------- رموز رياضية ثلاثية الأبعاد (sprites) ---------- */
const SY = ["π", "∫", "√", "Σ", "∞", "θ", "Δ", "x²", "f(x)", "lim", "dx", "sin", "e", "λ"];
const sprites = [];
SY.slice(0, mobile ? 9 : 14).forEach((s, i) => {
  const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d");
  x.font = "bold 150px 'Readex Pro', serif"; x.textAlign = "center"; x.textBaseline = "middle";
  x.shadowColor = "#ec4899"; x.shadowBlur = 30; x.fillStyle = "#fff"; x.fillText(s, 128, 136);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, opacity: 0.55, depthWrite: false }));
  sp.position.set((Math.random() - 0.5) * 34, (Math.random() - 0.5) * 24, -2 - Math.random() * 20);
  const sc = 1.6 + Math.random() * 1.6; sp.scale.set(sc, sc, 1);
  sp.userData = { vy: 0.15 + Math.random() * 0.35, ph: Math.random() * 6.28 };
  scene.add(sp); sprites.push(sp);
});

/* ---------- نجوم/جزيئات ---------- */
const PN = mobile ? 300 : 700, pos = new Float32Array(PN * 3);
for (let i = 0; i < PN; i++) { pos[i * 3] = (Math.random() - 0.5) * 60; pos[i * 3 + 1] = (Math.random() - 0.5) * 40; pos[i * 3 + 2] = -Math.random() * 30; }
const pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.BufferAttribute(pos, 3));
const stars = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xffe4f5, size: 0.09, transparent: true, opacity: 0.8, depthWrite: false }));
scene.add(stars);

/* ---------- المقاس ---------- */
function fit() {
  const w = innerWidth, h = innerHeight; R.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
  const dist = cam.position.z - DEPTH, vh = 2 * Math.tan((cam.fov * Math.PI) / 360) * dist, vw = vh * cam.aspect;
  bg.scale.set(vw * 1.3, vh * 1.3, 1); // أكبر من الشاشة عشان الكاميرا تتحرك بدون ما تبين الحواف
  const pa = (vw * 1.3) / (vh * 1.3);
  uni.uAspect.value.set(pa > texAspect ? 1 : pa / texAspect, pa > texAspect ? texAspect / pa : 1); // cover
  // مقاس ومكان الصور
  const pd = cam.position.z - PZ, ph = 2 * Math.tan((cam.fov * Math.PI) / 360) * pd, pw = ph * cam.aspect;
  upp = ph / innerHeight;
  const gap = pw * 0.025, Wp = Math.min(ph * 0.58 * 0.75, (pw * 0.97 - gap) / 2), H = Wp / 0.75;
  const stagePx = Math.round(H / upp + 90); document.documentElement.style.setProperty("--stageH", stagePx + "px");
  pSize = { w: Wp, h: H, x: (Wp + gap) / 2, y: ph * 0.5 - (66 + (stagePx - 40) / 2) * upp }; // جنب بعض بوسط المسرح
  portraits.forEach((m, i) => { m.scale.set(pSize.w, pSize.h, pSize.w); m.position.x = (i ? 1 : -1) * pSize.x; m.position.y = pSize.y; });
}
addEventListener("resize", fit); fit();

/* ---------- تفاعل: ماوس + ميلان الجوال + سكرول ---------- */
let mx = 0, my = 0, tx = 0, ty = 0, sc = 0, ts = 0, ps = 0;
addEventListener("pointermove", (e) => { mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; }, { passive: true });
addEventListener("deviceorientation", (e) => { if (e.gamma == null) return; mx = Math.max(-1, Math.min(1, e.gamma / 30)); my = Math.max(-1, Math.min(1, (e.beta - 45) / 30)); }, { passive: true });
addEventListener("scroll", () => { sc = scrollY; }, { passive: true });
window.bg3dPulse = (kind) => { pulse = kind === "good" ? 1 : kind === "bad" ? -1 : 0.6; };
let pulse = 0;

/* ---------- الحلقة ---------- */
const clock = new THREE.Clock();
function loop() {
  requestAnimationFrame(loop);
  if (document.hidden) return;
  const dt = Math.min(clock.getDelta(), 0.05), t = clock.elapsedTime;
  tx += (mx - tx) * 0.05; ty += (my - ty) * 0.05; ts += (sc - ts) * 0.08; ps += (sc - ps) * 0.25;
  const s = ts / Math.max(1, document.body.scrollHeight - innerHeight);
  cam.position.x = tx * 2.2 + Math.sin(t * 0.12) * 0.8;
  cam.position.y = -ty * 1.2 + Math.cos(t * 0.1) * 0.4 - s * 2;
  cam.lookAt(0, -s * 2, DEPTH * 0.3);
  cam.rotation.z += Math.sin(t * 0.07) * 0.015;
  uni.uT.value = t; uni.uMouse.value.set(tx, -ty);
  portraits.forEach((m) => { m.userData.u.uT.value = t; m.position.y = pSize.y + Math.sin(t * 0.6 + m.position.x) * 0.2 + (window.__stage === false ? 0 : ps * upp * 0.85); });
  bg.rotation.y = tx * 0.05; bg.rotation.x = ty * 0.04;
  pulse *= 0.94;
  objs.forEach((o, i) => { const u = o.userData;
    o.rotation.x += u.rx * dt * (1 + Math.abs(pulse) * 6); o.rotation.y += u.ry * dt * (1 + Math.abs(pulse) * 6);
    o.position.y = u.y0 + Math.sin(t * 0.5 + u.fy) * u.amp;
    o.scale.setScalar((0.5 + (i % 5) * 0.2) * (1 + Math.max(0, pulse) * 0.25)); });
  sprites.forEach((p) => { p.position.y += p.userData.vy * dt; if (p.position.y > 14) p.position.y = -14; p.material.rotation = Math.sin(t * 0.4 + p.userData.ph) * 0.3; });
  stars.rotation.y = t * 0.01; stars.rotation.x = Math.sin(t * 0.05) * 0.05;
  l1.position.x = Math.sin(t * 0.3) * 12; l2.position.y = Math.cos(t * 0.25) * 9;
  R.render(scene, cam);
}
if (RM) R.render(scene, cam); else loop();

// لون الضباب مع الثيم
new MutationObserver(() => { const light = document.documentElement.dataset.theme === "light"; scene.fog.color.set(light ? 0xf3e8ff : 0x1d0b45); portraits.forEach((m) => (m.userData.u.uLight.value = light ? 1 : 0)); })
  .observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
