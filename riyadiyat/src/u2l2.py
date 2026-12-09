from lib import *
import sympy as sp
import math

lesson(2, 2)
B = lambda p: f"كتاب الطالب ص{p}"
W = lambda p: f"كتاب التمارين ص{p}"
FN = {"sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "csc": sp.csc, "sec": sp.sec, "cot": sp.cot}
L = lambda v: "\\text{غير معرّف}" if v in (sp.zoo, sp.nan) or v.has(sp.zoo) else sp.latex(sp.nsimplify(sp.radsimp(v)))


def six(x, y):
    r = sp.sqrt(x * x + y * y)
    v = {"sin": y / r, "cos": x / r, "tan": sp.Rational(y, x) if x else sp.zoo,
         "csc": r / y if y else sp.zoo, "sec": r / x if x else sp.zoo, "cot": sp.Rational(x, y) if y else sp.zoo}
    return {k: sp.radsimp(val) if val != sp.zoo else val for k, val in v.items()}, r


def show(v, keys):
    return "، ".join(f"$\\{k}\\theta = {L(v[k])}$" for k in keys)


def sixq(x, y, intro, src, img=None, why=""):
    v, r = six(x, y)
    for keys in (["sin", "cos", "tan"], ["csc", "sec", "cot"]):
        good = show(v, keys)
        w1 = show({k: -v[k] if v[k] != sp.zoo else v[k] for k in v}, keys)
        sw = dict(v); sw["sin"], sw["cos"] = v["cos"], v["sin"]; sw["csc"], sw["sec"] = v["sec"], v["csc"]
        sw["tan"], sw["cot"] = v["cot"], v["tan"]
        w2 = show(sw, keys)
        w3d = dict(v)
        k0 = keys[2]
        w3d[k0] = sp.radsimp(1 / v[k0]) if v[k0] not in (0, sp.zoo) else sp.Integer(1)
        w3d[keys[0]] = -v[keys[0]]
        w3 = show(w3d, keys)
        Q(f"{intro} قيم ${', '.join('\\' + k + ' \\theta' for k in keys)}$:", good, [w1, w2, w3],
          (why or f"$r = \\sqrt{{x^2 + y^2}} = {sp.latex(r)}$، ثم نطبّق التعريفات: $\\sin\\theta = \\frac{{y}}{{r}}$، $\\cos\\theta = \\frac{{x}}{{r}}$، $\\tan\\theta = \\frac{{y}}{{x}}$ ومقلوباتها.") + " " + good,
          src, img)


def val(f, ang, label, src):
    """ang: sympy angle in radians"""
    v = FN[f](ang)
    good = m(L(v))
    cands = [-v, FN[{"sin": "cos", "cos": "sin", "tan": "cot", "cot": "tan", "sec": "csc", "csc": "sec"}[f]](ang), 1 / v if v not in (0, sp.zoo) else sp.Integer(1), v + 1 if v not in (sp.zoo,) else sp.Integer(0)]
    ws = []
    for c in cands:
        s = m(L(c))
        if s != good and s not in ws:
            ws.append(s)
    for extra in ["$0$", "$1$", "$-1$", "$\\text{غير معرّف}$", "$\\frac{1}{2}$"]:
        if extra != good and extra not in ws:
            ws.append(extra)
    deg = sp.nsimplify(ang * 180 / sp.pi)
    Q(f"قيمة ${label}$:", good, ws,
      f"الزاوية تكافئ ${sp.latex(deg)}^\\circ$؛ نجد الزاوية المشتركة بين $0^\\circ$ و$360^\\circ$ ثم الزاوية المرجعية، ونحدد الإشارة حسب الربع: ${label} = {L(v)}$", src)


def rest(f, value, cond, quad, src):
    """quad 1..4: choose point"""
    sx = 1 if quad in (1, 4) else -1
    sy = 1 if quad in (1, 2) else -1
    value = sp.nsimplify(value)
    # build x,y,r
    if f in ("sin", "csc"):
        s = value if f == "sin" else 1 / value
        y, r = s, sp.Integer(1)
        x = sx * sp.sqrt(1 - y * y)
    elif f in ("cos", "sec"):
        c = value if f == "cos" else 1 / value
        x, r = c, sp.Integer(1)
        y = sy * sp.sqrt(1 - x * x)
    else:
        t = value if f == "tan" else 1 / value
        x = sx * sp.Integer(1)
        y = t * x
        r = sp.sqrt(x * x + y * y)
    vals = {"sin": y / r, "cos": x / r, "tan": y / x, "csc": r / y, "sec": r / x, "cot": x / y}
    vals = {k: sp.radsimp(sp.nsimplify(v)) for k, v in vals.items()}
    keys = [k for k in ["sin", "cos", "tan", "csc", "sec", "cot"] if k != f]
    good = "، ".join(f"$\\{k}\\theta = {sp.latex(vals[k])}$" for k in keys)
    flip = dict(vals)
    for k in keys:
        if k in (("cos", "sec") if f in ("sin", "csc") else ("sin", "csc") if f in ("cos", "sec") else ("sin", "cos", "csc", "sec")):
            flip[k] = -flip[k]
    w1 = "، ".join(f"$\\{k}\\theta = {sp.latex(flip[k])}$" for k in keys)
    w2 = "، ".join(f"$\\{k}\\theta = {sp.latex(-vals[k])}$" for k in keys)
    sw = dict(vals); sw["sin"], sw["cos"], sw["csc"], sw["sec"], sw["tan"], sw["cot"] = vals["cos"], vals["sin"], vals["sec"], vals["csc"], vals["cot"], vals["tan"]
    w3 = "، ".join(f"$\\{k}\\theta = {sp.latex(sw[k])}$" for k in keys)
    w4d = dict(vals); w4d["tan"], w4d["cot"] = -vals["tan"], -vals["cot"]; w4d["sin"] = sp.radsimp(vals["sin"] * 2)
    w4 = "، ".join(f"$\\{k}\\theta = {sp.latex(w4d[k])}$" for k in keys)
    qn = ["الأول", "الثاني", "الثالث", "الرابع"][quad - 1]
    Q(f"إذا كان $\\{f}\\theta = {sp.latex(value)}$ حيث ${cond}$، فإن قيم الاقترانات الخمسة المتبقية:", good, [w1, w2, w3, w4],
      f"من الإشارتين تقع $\\theta$ في الربع {qn}. نختار نقطة على ضلع الانتهاء ونجد $r$ ثم نطبّق التعريفات.", src)


def inv(f, arg, label, ans, src):
    a = sp.sympify(ans)
    alts = [-a, sp.pi / 2 - a, a + sp.pi, sp.pi - a, 2 * a, a / 2]
    ws = []
    for c in alts:
        s = m(sp.latex(sp.nsimplify(c)))
        if s != m(sp.latex(a)) and s not in ws:
            ws.append(s)
    rng = {"sin": "\\left[-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right]", "cos": "[0, \\pi]", "tan": "\\left(-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right)"}[f]
    Q(f"قيمة $\\{f}^{{-1}}\\left({label}\\right)$ في الفترة ${rng}$:", m(sp.latex(a)), ws,
      f"نبحث عن الزاوية في الفترة ${rng}$ التي ${'جيبها' if f == 'sin' else 'جيب تمامها' if f == 'cos' else 'ظلها'}$ يساوي ${label}$: هي ${sp.latex(a)}$.", src)


pi = sp.pi
# ---------- book ----------
Q("قياس الزاوية بين رابطتي $O\\!-\\!H$ في جزيء الماء $\\frac{7\\pi}{12}$ تقريبًا. قيمة $\\cos\\frac{7\\pi}{12}$ تقريبًا:", "$-0.259$", ["$0.259$", "$0.966$", "$-0.966$"],
  "$\\frac{7\\pi}{12} = 105^\\circ$ في الربع الثاني، زاويتها المرجعية $75^\\circ$: $\\cos 105^\\circ = -\\cos 75^\\circ \\approx -0.259$", B(63))
sixq(12, 5, "في مثلث قائم ضلعا الزاوية القائمة 5 (مجاور لـ $\\theta$) و12 (مقابل). ", B(64), None, "الوتر $= \\sqrt{5^2 + 12^2} = 13$.")
Q("مثلث قائم وتره 7 والضلع المقابل للزاوية $\\theta$ طوله 5. قيمة $\\cos\\theta$ و$\\tan\\theta$:", "$\\cos\\theta = \\frac{2\\sqrt6}{7}$، $\\tan\\theta = \\frac{5}{2\\sqrt6}$",
  ["$\\cos\\theta = \\frac{5}{7}$، $\\tan\\theta = \\frac{5}{2\\sqrt6}$", "$\\cos\\theta = \\frac{2\\sqrt6}{7}$، $\\tan\\theta = \\frac{2\\sqrt6}{5}$", "$\\cos\\theta = \\frac{7}{2\\sqrt6}$، $\\tan\\theta = \\frac{5}{7}$"],
  "المجاور $= \\sqrt{49 - 25} = \\sqrt{24} = 2\\sqrt6$.", B(64))
sixq(-3, -5, "تقع النقطة $(-3, -5)$ على ضلع انتهاء الزاوية $\\theta$ المرسومة في الوضع القياسي.", B(65))
sixq(1, -3, "تقع النقطة $(1, -3)$ على ضلع انتهاء الزاوية $\\theta$ المرسومة في الوضع القياسي.", B(65))
for f, ang, lab in [("cot", 3 * pi / 2, "\\cot 270^\\circ"), ("csc", -pi, "\\csc(-\\pi)"), ("cos", 4 * pi, "\\cos 4\\pi"), ("sin", 3 * pi, "\\sin 3\\pi"),
                    ("tan", pi / 2, "\\tan 90^\\circ"), ("sec", -3 * pi / 2, "\\sec\\left(-\\frac{3\\pi}{2}\\right)")]:
    val(f, ang, lab, B(67))
for f, ang, lab in [("sin", 3 * pi / 4, "\\sin 135^\\circ"), ("cos", sp.Rational(10, 3) * pi, "\\cos 600^\\circ"), ("csc", sp.Rational(17, 6) * pi, "\\csc\\frac{17\\pi}{6}"),
                    ("cot", -sp.Rational(4, 3) * pi, "\\cot\\left(-\\frac{4\\pi}{3}\\right)"), ("sin", sp.Rational(7, 6) * pi, "\\sin 210^\\circ"),
                    ("cos", sp.Rational(17, 6) * pi, "\\cos 510^\\circ"), ("sec", sp.Rational(11, 4) * pi, "\\sec\\frac{11\\pi}{4}"), ("tan", -sp.Rational(2, 3) * pi, "\\tan\\left(-\\frac{2\\pi}{3}\\right)")]:
    val(f, ang, lab, B(70))
rest("tan", -4, "\\sin\\theta < 0", 4, B(70))
rest("sec", 2, "\\sin\\theta < 0", 4, B(71))
inv("sin", 0, "\\frac12", "pi/6", B(73)); inv("cos", 0, "\\frac{\\sqrt3}{2}", "pi/6", B(73)); inv("tan", 0, "1", "pi/4", B(73))
inv("sin", 0, "\\frac{1}{\\sqrt2}", "pi/4", B(73)); inv("cos", 0, "0", "pi/2", B(73)); inv("tan", 0, "-\\frac{1}{\\sqrt3}", "-pi/6", B(73))
Q("مجال الاقتران $y = \\cos^{-1} x$ ومداه:", "المجال $[-1, 1]$، المدى $[0, \\pi]$", ["المجال $[0, \\pi]$، المدى $[-1, 1]$", "المجال $\\mathbb{R}$، المدى $[0, \\pi]$", "المجال $[-1, 1]$، المدى $\\left[-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right]$"],
  "قصرنا مجال $\\cos$ على $[0, \\pi]$ ليصبح واحدًا لواحد.", B(72))
Q("مجال الاقتران $y = \\tan^{-1} x$ ومداه:", "المجال $\\mathbb{R}$، المدى $\\left(-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right)$", ["المجال $[-1, 1]$، المدى $\\left(-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right)$", "المجال $\\mathbb{R}$، المدى $\\left[-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right]$", "المجال $\\left(-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right)$، المدى $\\mathbb{R}$"],
  "الظل معرّف على $\\left(-\\frac{\\pi}{2}, \\frac{\\pi}{2}\\right)$ ويأخذ كل القيم الحقيقية.", B(72))
Q("اقتران الجيب $y = \\sin x$ ليس له اقتران عكسي على مجاله كاملًا لأن:", "ليس واحدًا لواحد (يفشل في اختبار الخط الأفقي)", ["مداه $[-1, 1]$", "غير متصل", "دوري بطول دورة $\\pi$"], "المستقيم الأفقي يقطع منحناه في أكثر من نقطة.", B(71))
sixq(6 * 1, 3, "مثلث قائم وتره 9 والضلع المقابل للزاوية $\\theta$ طوله 3، أي أن النقطة $(6\\sqrt2, 3)$ تمثّله؛ ", B(74)) if False else None
for opp, adj, hyp, desc in [(sp.Integer(3), 6 * sp.sqrt(2), 9, "الوتر 9 والمقابل 3"), (4 * sp.sqrt(14), sp.Integer(10), 18, "الوتر 18 والمجاور 10"), (4 * sp.sqrt(30), sp.Integer(14), 26, "الوتر 26 والمجاور 14")]:
    s, c, t = sp.radsimp(opp / hyp), sp.radsimp(adj / hyp), sp.radsimp(opp / adj)
    good = f"$\\sin\\theta = {sp.latex(s)}$، $\\cos\\theta = {sp.latex(c)}$، $\\tan\\theta = {sp.latex(t)}$"
    Q(f"مثلث قائم الزاوية فيه بالنسبة للزاوية $\\theta$: {desc}. قيم $\\sin\\theta, \\cos\\theta, \\tan\\theta$:", good,
      [f"$\\sin\\theta = {sp.latex(c)}$، $\\cos\\theta = {sp.latex(s)}$، $\\tan\\theta = {sp.latex(sp.radsimp(1 / t))}$",
       f"$\\sin\\theta = {sp.latex(s)}$، $\\cos\\theta = {sp.latex(c)}$، $\\tan\\theta = {sp.latex(sp.radsimp(1 / t))}$",
       f"$\\sin\\theta = {sp.latex(sp.radsimp(1 / s))}$، $\\cos\\theta = {sp.latex(sp.radsimp(1 / c))}$، $\\tan\\theta = {sp.latex(t)}$"],
      f"الضلع الثالث بنظرية فيثاغورس، ثم $\\csc, \\sec, \\cot$ مقلوبات هذه القيم.", B(74))
for x, y in [(-12, 5), (3, -3), (-2, -5), (3, 7)]:
    sixq(x, y, f"تقع النقطة $({x}, {y})$ على ضلع انتهاء الزاوية $\\theta$.", B(74))
for f, ang, lab in [("sec", sp.Rational(3, 4) * pi, "\\sec 135^\\circ"), ("tan", -sp.Rational(3, 4) * pi, "\\tan\\left(-\\frac{3\\pi}{4}\\right)"), ("cot", sp.Rational(8, 3) * pi, "\\cot\\frac{8\\pi}{3}"),
                    ("cos", sp.Rational(7, 4) * pi, "\\cos\\frac{7\\pi}{4}"), ("sec", sp.Rational(15, 4) * pi, "\\sec\\frac{15\\pi}{4}"), ("csc", -sp.Rational(7, 2) * pi, "\\csc(-630^\\circ)"),
                    ("tan", 7 * pi, "\\tan 7\\pi"), ("sin", -sp.Rational(2, 3) * pi, "\\sin\\left(-\\frac{2\\pi}{3}\\right)")]:
    val(f, ang, lab, B(74))
rest("cos", sp.Rational(-7, 12), "\\tan\\theta > 0", 3, B(74))
rest("sec", 5, "\\sin\\theta < 0", 4, B(74))
rest("cot", sp.Rational(1, 4), "\\sin\\theta < 0", 3, B(74))
rest("csc", 2, "\\cos\\theta > 0", 1, B(74))
inv("sin", 0, "-\\frac{\\sqrt3}{2}", "-pi/3", B(75)); inv("tan", 0, "\\sqrt3", "pi/3", B(75)); inv("cos", 0, "\\frac{\\sqrt2}{2}", "pi/4", B(75))
for lab, ans in [("\\cos\\frac{13\\pi}{12}", "-0.966"), ("\\cos\\frac{11\\pi}{12}", "-0.966"), ("\\cos\\frac{-\\pi}{12}", "0.966"), ("\\cos\\frac{23\\pi}{12}", "0.966")]:
    Q(f"إذا كان $\\cos\\frac{{\\pi}}{{12}} = 0.966$ فإن ${lab}$ يساوي:", m(ans), [m(a) for a in ["0.966", "-0.966", "0.259", "-0.259"] if a != ans],
      "الزاوية المرجعية $\\frac{\\pi}{12}$، والإشارة حسب الربع (جيب التمام موجب في الربعين الأول والرابع، وسالب في الثاني والثالث).", B(75))
Q("قيمة $\\left(\\cos\\frac{3\\pi}{4}\\right)^2 + \\left(\\sin\\frac{4\\pi}{3}\\right)^2 + \\left(\\cos\\frac{5\\pi}{4}\\right)^2$:", "$\\frac74$", ["$\\frac54$", "$2$", "$\\frac32$"],
  "$\\frac12 + \\frac34 + \\frac12 = \\frac74$", B(75))
Q("قيمة $\\sin\\frac{\\pi}{3} - \\sin\\frac{2\\pi}{3} + \\sin\\pi - \\sin\\frac{4\\pi}{3} + \\sin\\frac{5\\pi}{3} - \\sin 2\\pi$:", "$0$", ["$\\sqrt3$", "$-\\sqrt3$", "$1$"],
  "$\\frac{\\sqrt3}{2} - \\frac{\\sqrt3}{2} + 0 + \\frac{\\sqrt3}{2} - \\frac{\\sqrt3}{2} - 0 = 0$", B(75))
Q("قطاعان من دائرتين متحدتي المركز نصفا قطريهما $2x$ و$3x$، وزاويتهما $0.75$، ومساحة الجزء المظلل بينهما $30\\,cm^2$. قيمة $x$:", "$4$", ["$16$", "$2$", "$8$"],
  "$\\frac12 (0.75)(9x^2 - 4x^2) = 1.875x^2 = 30$ ← $x^2 = 16$ ← $x = 4$", B(75), bimg(75, 55, 685, 240, 790, "b75_29"))
Q("قيمة $\\tan 210^\\circ + \\tan 240^\\circ$:", "$\\frac{4\\sqrt3}{3}$", ["$\\frac{2\\sqrt3}{3}$", "$-\\frac{4\\sqrt3}{3}$", "$1 + \\sqrt3$"], "$\\frac{1}{\\sqrt3} + \\sqrt3 = \\frac{4}{\\sqrt3} = \\frac{4\\sqrt3}{3}$", B(75))
Q("قيمة $\\dfrac{\\sin 30^\\circ + \\sin 60^\\circ}{\\sin 45^\\circ}$:", "$\\frac12(\\sqrt2 + \\sqrt6)$", ["$\\frac12(1 + \\sqrt3)$", "$\\sqrt2 + \\sqrt6$", "$\\frac{\\sqrt2}{2}(1 + \\sqrt2)$"],
  "$\\frac{\\frac12 + \\frac{\\sqrt3}{2}}{\\frac{1}{\\sqrt2}} = \\frac{\\sqrt2(1 + \\sqrt3)}{2} = \\frac{\\sqrt2 + \\sqrt6}{2}$", B(75))
Q("قيمة $\\cos 30^\\circ + \\cos 45^\\circ + \\cos 60^\\circ$:", "$\\frac12(1 + \\sqrt2 + \\sqrt3)$", ["$\\frac12(1 + \\sqrt3)$", "$1 + \\sqrt2 + \\sqrt3$", "$\\frac{3}{2}$"],
  "$\\frac{\\sqrt3}{2} + \\frac{\\sqrt2}{2} + \\frac12$", B(75))
Q("إشارة $\\sin\\theta$ و$\\cos\\theta$ عندما يقع ضلع انتهاء $\\theta$ في الربع الثالث:", "كلاهما سالب", ["كلاهما موجب", "$\\sin$ موجب و$\\cos$ سالب", "$\\sin$ سالب و$\\cos$ موجب"], "في الربع الثالث $x < 0$ و$y < 0$.", B(68))
Q("الزاوية المرجعية للزاوية $\\theta$ الواقعة في الربع الرابع:", "$\\theta' = 360^\\circ - \\theta$", ["$\\theta' = \\theta - 180^\\circ$", "$\\theta' = 180^\\circ - \\theta$", "$\\theta' = \\theta$"], "هي الزاوية الحادة بين ضلع الانتهاء والمحور $x$.", B(67))

# ---------- workbook ----------
sixq(15, 8, "مثلث قائم أضلاعه 8 (مقابل $\\theta$) و15 (مجاور) و17 (وتر).", W(31), None, "الوتر 17.")
sixq(9, 12, "مثلث قائم فيه المجاور لـ $\\theta$ يساوي 9 والمقابل 12.", W(31), None, "الوتر $= 15$.")
Q("مثلث قائم وتره 6 والمقابل للزاوية $\\theta$ طوله 4. قيمة $\\cos\\theta$ و$\\tan\\theta$:", "$\\cos\\theta = \\frac{\\sqrt5}{3}$، $\\tan\\theta = \\frac{2\\sqrt5}{5}$",
  ["$\\cos\\theta = \\frac23$، $\\tan\\theta = \\frac{2\\sqrt5}{5}$", "$\\cos\\theta = \\frac{\\sqrt5}{3}$، $\\tan\\theta = \\frac{\\sqrt5}{2}$", "$\\cos\\theta = \\frac{3}{\\sqrt5}$، $\\tan\\theta = 2$"],
  "المجاور $= \\sqrt{36 - 16} = 2\\sqrt5$؛ $\\cos\\theta = \\frac{2\\sqrt5}{6}$، $\\tan\\theta = \\frac{4}{2\\sqrt5}$.", W(31))
for x, y in [(-6, 6), (5, -3), (-8, 15)]:
    sixq(x, y, f"تقع النقطة $({x}, {y})$ على ضلع انتهاء الزاوية $\\theta$.", W(31))
for f, ang, lab in [("sin", -pi / 4, "\\sin\\left(-\\frac{\\pi}{4}\\right)"), ("cos", sp.Rational(7, 6) * pi, "\\cos\\frac{7\\pi}{6}"), ("tan", sp.Rational(13, 6) * pi, "\\tan\\frac{13\\pi}{6}"),
                    ("sec", -sp.Rational(5, 6) * pi, "\\sec(-150^\\circ)"), ("cot", sp.Rational(4, 3) * pi, "\\cot\\frac{4\\pi}{3}"), ("sin", sp.Rational(5, 3) * pi, "\\sin 300^\\circ")]:
    val(f, ang, lab, W(31))
rest("csc", 2, "\\cos\\theta < 0", 2, W(31))
rest("cot", 1, "\\sin\\theta > 0", 1, W(31))
rest("sin", sp.Rational(-1, 5), "\\cos\\theta > 0", 4, W(31))
rest("sec", sp.sqrt(3), "\\sin\\theta < 0", 4, W(31))
for x, y in [(4, -3), (-6, -8), (-12, -9)]:
    sixq(x, y, f"ضلع انتهاء الزاوية $\\theta$ يمر بالنقطة $({x}, {y})$.", W(32))
Q("إذا كان $f(x) = \\sin x$ فإن $f\\left(\\frac{4\\pi}{3} + \\frac{\\pi}{6}\\right) + f\\left(\\frac{4\\pi}{3}\\right) + f\\left(\\frac{\\pi}{6}\\right)$ يساوي:", "$-\\frac12 - \\frac{\\sqrt3}{2}$",
  ["$-\\frac12 + \\frac{\\sqrt3}{2}$", "$0$", "$-1 - \\sqrt3$"], "$\\sin\\frac{3\\pi}{2} + \\sin\\frac{4\\pi}{3} + \\sin\\frac{\\pi}{6} = -1 - \\frac{\\sqrt3}{2} + \\frac12$", W(32))
Q("إذا كان $g(x) = \\cos x$ و$h(x) = 2x$ فإن $(h \\circ g)\\left(\\frac{17\\pi}{3}\\right)$:", "$1$", ["$-1$", "$\\sqrt3$", "$\\frac12$"], "$2\\cos\\frac{17\\pi}{3} = 2\\cos\\frac{5\\pi}{3} = 2 \\cdot \\frac12 = 1$", W(32))
Q("إذا كان $f(x) = \\sin x$ و$h(x) = 2x$ فإن $(h \\circ f)\\left(\\frac{11\\pi}{4}\\right)$:", "$\\sqrt2$", ["$-\\sqrt2$", "$\\frac{\\sqrt2}{2}$", "$0$"], "$2\\sin\\frac{11\\pi}{4} = 2\\sin\\frac{3\\pi}{4} = 2 \\cdot \\frac{\\sqrt2}{2}$", W(32))
for lab, ans, why in [("\\cos 560^\\circ", "-0.940", "$560 - 360 = 200^\\circ$ في الربع الثالث: $-\\cos 20^\\circ$"), ("\\sin 430^\\circ", "0.940", "$430 - 360 = 70^\\circ$"),
                      ("\\sin 470^\\circ", "0.940", "$470 - 360 = 110^\\circ$، $\\sin 110^\\circ = \\sin 70^\\circ$"), ("\\cos(-380^\\circ)", "0.940", "$-380 + 720 = 340^\\circ$ في الرابع: $\\cos 20^\\circ$")]:
    Q(f"إذا كان $\\sin 70^\\circ = \\cos 20^\\circ = 0.940$ فإن ${lab}$:", m(ans), [m(a) for a in ["0.940", "-0.940", "0.342", "-0.342"] if a != ans], why, W(32))
ta = 8 * math.tan(1.1)
sh = 8 * ta - 0.5 * 64 * 2.2
Q("دائرة مركزها $O$ ونصف قطرها $8\\,cm$، و$\\overline{TA}$ مماس، و$m\\angle AOT = 1.1$ راديان. طول $TA$ تقريبًا:", f"${ta:.1f}\\,cm$", ["$8.8\\,cm$", "$7.1\\,cm$", f"${8 / math.tan(1.1):.1f}\\,cm$"],
  "المثلث $OAT$ قائم في $A$: $TA = 8\\tan 1.1$", W(32), wimg(32, 85, 755, 310, 935, "w32_27"))
Q("في الشكل نفسه، مساحة الجزء المظلل (بين المماسين والدائرة) تقريبًا:", f"${sh:.1f}\\,cm^2$", [f"${8 * ta:.1f}\\,cm^2$", f"${0.5 * 64 * 2.2:.1f}\\,cm^2$", f"${4 * ta - 0.5 * 64 * 1.1:.1f}\\,cm^2$"],
  f"مساحة الشكل الرباعي $OATB = 2 \\times \\frac12 (8)(TA) \\approx {8 * ta:.1f}$، مطروحًا منها القطاع $\\frac12 (64)(2.2) = 70.4$.", W(32))

# ---------- generated ----------
angles = [(30, "sin"), (45, "cos"), (60, "tan"), (120, "sin"), (135, "tan"), (150, "cos"), (210, "tan"), (225, "sin"), (240, "cos"), (300, "tan"),
          (315, "sec"), (330, "csc"), (390, "sin"), (-30, "cos"), (-45, "tan"), (-120, "sin"), (480, "cos"), (-300, "sin"), (180, "cos"), (270, "sin"),
          (360, "tan"), (-90, "cos"), (90, "cot"), (450, "sin"), (510, "tan"), (-225, "cot"), (660, "sec"), (-150, "csc")]
for deg, f in angles:
    val(f, sp.Rational(deg, 180) * pi, f"\\{f} {deg}^\\circ" if deg >= 0 else f"\\{f}({deg}^\\circ)", "توليد")
for n, d, f in [(5, 6, "sin"), (7, 4, "tan"), (2, 3, "cos"), (11, 6, "cot"), (5, 4, "sec"), (-7, 6, "sin"), (9, 4, "cos"), (-5, 3, "tan"), (19, 6, "cos"), (3, 2, "csc")]:
    a = sp.Rational(n, d) * pi
    val(f, a, f"\\{f}\\left({sp.latex(a)}\\right)", "توليد")
for x, y in [(3, 4), (-5, 12), (-7, -24), (8, -6), (1, 1), (-2, 4), (0, 5)]:
    if x == 0:
        continue
    sixq(x, y, f"ضلع انتهاء الزاوية $\\theta$ يمر بالنقطة $({x}, {y})$.", "توليد")
for f, v, cond, qd in [("sin", sp.Rational(3, 5), "\\cos\\theta < 0", 2), ("cos", sp.Rational(5, 13), "\\sin\\theta < 0", 4), ("tan", sp.Rational(-3, 4), "\\cos\\theta < 0", 2),
                       ("tan", 2, "\\sin\\theta < 0", 3), ("sec", -3, "\\tan\\theta > 0", 3), ("csc", -sp.Rational(5, 4), "\\cos\\theta > 0", 4)]:
    rest(f, v, cond, qd, "توليد")
for f, lab, ans in [("sin", "-\\frac12", "-pi/6"), ("cos", "-\\frac12", "2*pi/3"), ("tan", "-1", "-pi/4"), ("cos", "-\\frac{\\sqrt2}{2}", "3*pi/4"), ("sin", "1", "pi/2"),
                    ("cos", "1", "0"), ("tan", "0", "0"), ("sin", "\\frac{\\sqrt3}{2}", "pi/3"), ("cos", "-1", "pi"), ("tan", "\\frac{1}{\\sqrt3}", "pi/6")]:
    inv(f, 0, lab, ans, "توليد")
for deg, ref in [(160, 20), (250, 70), (305, 55), (-100, 80), (400, 40), (5 * 180 / 6, 30)]:
    deg = int(deg)
    Q(f"الزاوية المرجعية للزاوية ${deg}^\\circ$:", m(f"{ref}^\\circ"), [m(f"{v}^\\circ") for v in {180 - ref, 90 - ref, ref + 90, 360 - ref} - {ref}],
      "الزاوية الحادة بين ضلع الانتهاء والمحور $x$.")
Q("في أيّ ربع يقع ضلع انتهاء $\\theta$ إذا كان $\\tan\\theta < 0$ و$\\sin\\theta > 0$؟", "الربع الثاني", ["الربع الأول", "الربع الثالث", "الربع الرابع"], "الجيب موجب في الأول والثاني، والظل سالب في الثاني والرابع.")
Q("في أيّ ربع يقع ضلع انتهاء $\\theta$ إذا كان $\\sec\\theta > 0$ و$\\cot\\theta < 0$؟", "الربع الرابع", ["الربع الأول", "الربع الثاني", "الربع الثالث"], "$\\cos > 0$ في الأول والرابع، و$\\cot < 0$ في الثاني والرابع.")
Q("قيمة $\\sin^2 50^\\circ + \\cos^2 50^\\circ$:", "$1$", ["$0$", "$2$", "$\\sin 100^\\circ$"], "$\\sin^2\\theta + \\cos^2\\theta = \\frac{y^2 + x^2}{r^2} = 1$")
