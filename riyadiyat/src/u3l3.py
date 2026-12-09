from lib3 import *

lesson(3, 3)
B = lambda p: f"كتاب الطالب ص{p}"
W = lambda p: f"كتاب التمارين ص{p}"
S = sp.Rational
oo = sp.oo


def crit(f):
    return sorted([c for c in sp.solve(sp.diff(f, x), x) if c.is_real], key=lambda v: float(v))


def pts(f, xs):
    return "، ".join(f"$({sp.latex(a)}, {sp.latex(f.subs(x, a))})$" for a in xs) if xs else "لا توجد نقاط حرجة"


def critQ(lab, f, src):
    cs = [c for c in crit(f) if c.is_real]
    good = pts(f, cs)
    ws = [pts(f, [-c for c in cs]) if cs and any(c != 0 for c in cs) else "$(1, " + sp.latex(f.subs(x, 1)) + ")$",
          "، ".join(f"$({sp.latex(a)}, {sp.latex(f.subs(x, a) + 1)})$" for a in cs) if cs else "$(0, " + sp.latex(f.subs(x, 0)) + ")$",
          pts(f, cs[:1]) if len(cs) > 1 else pts(f, [cs[0] + 1]) if cs else "$(-1, " + sp.latex(f.subs(x, -1)) + ")$",
          "لا توجد نقاط حرجة" if cs else pts(f, [0]), pts(f, [c + 1 for c in cs]) if cs else "$(2, " + sp.latex(f.subs(x, 2)) + ")$"]
    return Q(f"النقاط الحرجة للاقتران ${lab}$:", good, ws, f"$f'(x) = {sp.latex(sp.factor(sp.diff(f, x)))} = 0$" + (f" ← $x = {', '.join(sp.latex(c) for c in cs)}$" if cs else " ليس لها حل حقيقي"), src)


def iv(a, b):
    la = "-\\infty" if a == -oo else sp.latex(a)
    lb = "\\infty" if b == oo else sp.latex(b)
    return f"({la}, {lb})"


def intervals(f):
    cs = [c for c in crit(f) if c.is_real]
    edges = [-oo] + cs + [oo]
    inc, dec = [], []
    for a, b in zip(edges, edges[1:]):
        tp = (a + b) / 2 if a != -oo and b != oo else (b - 1 if a == -oo and b != oo else a + 1 if b == oo and a != -oo else 0)
        sgn = sp.diff(f, x).subs(x, tp)
        (inc if sgn > 0 else dec).append((a, b))

    def merge(L):  # merge adjacent intervals sharing an endpoint where derivative doesn't change sign
        out = []
        for a, b in L:
            if out and out[-1][1] == a:
                out[-1] = (out[-1][0], b)
            else:
                out.append((a, b))
        return out
    return merge(inc), merge(dec)


def ids(L):
    return " و".join(f"${iv(a, b)}$" for a, b in L) if L else "لا يوجد"


def incQ(lab, f, src):
    inc, dec = intervals(f)
    txt = lambda I, D: f"متزايد في: {ids(I)}؛ متناقص في: {ids(D)}"
    good = txt(inc, dec)
    cs = [c for c in crit(f) if c.is_real]
    ws = [txt(dec, inc)]
    if cs:
        sh = [(a + 1 if a != -oo else a, b + 1 if b != oo else b) for a, b in inc]
        shd = [(a + 1 if a != -oo else a, b + 1 if b != oo else b) for a, b in dec]
        ws.append(txt(sh, shd))
        ng = [(-b, -a) for a, b in inc]
        ngd = [(-b, -a) for a, b in dec]
        ws.append(txt(sorted(ng, key=lambda p: float(p[0]) if p[0] != -oo else -1e9), sorted(ngd, key=lambda p: float(p[0]) if p[0] != -oo else -1e9)))
    ws += [txt([(-oo, oo)], []), txt([], [(-oo, oo)]), txt([(0, oo)], [(-oo, 0)]), txt([(-oo, 0)], [(0, oo)])]
    return Q(f"فترات التزايد والتناقص للاقتران ${lab}$:", good, ws, f"$f'(x) = {sp.latex(sp.factor(sp.diff(f, x)))}$، وندرس إشارتها حول القيم الحرجة.", src)


def extr(f):
    cs = [c for c in crit(f) if c.is_real]
    mx, mn = [], []
    d = sp.diff(f, x)
    for c in cs:
        l, r = d.subs(x, c - S(1, 1000)), d.subs(x, c + S(1, 1000))
        if l > 0 and r < 0:
            mx.append(c)
        elif l < 0 and r > 0:
            mn.append(c)
    return mx, mn


def ext_txt(f, mx, mn):
    parts = []
    if mx:
        parts.append("عظمى محلية " + "، ".join(f"${sp.latex(f.subs(x, c))}$ عند $x = {sp.latex(c)}$" for c in mx))
    if mn:
        parts.append("صغرى محلية " + "، ".join(f"${sp.latex(f.subs(x, c))}$ عند $x = {sp.latex(c)}$" for c in mn))
    return "؛ ".join(parts) if parts else "لا توجد قيم قصوى محلية"


def extQ(lab, f, src, extra_s=""):
    mx, mn = extr(f)
    good = ext_txt(f, mx, mn)
    ws = [ext_txt(f, mn, mx)]
    if mx or mn:
        ws.append("لا توجد قيم قصوى محلية")
        g = lambda L: [c + 1 for c in L]
        ws.append(ext_txt(f, g(mx), g(mn)))
        ws.append(ext_txt(f, mx, []) if mx and mn else ext_txt(f, [], mx + mn) if mx else ext_txt(f, mn, []) + " ونقطة انعطاف")
        ws.append(ext_txt(f, [-c for c in mx], [-c for c in mn]))
    else:
        ws += [ext_txt(f, [0], []), ext_txt(f, [], [0]), ext_txt(f, [1], [-1])]
    return Q(f"القيم القصوى المحلية (إن وُجدت) للاقتران ${lab}$:", good, ws,
             f"$f'(x) = {sp.latex(sp.factor(sp.diff(f, x)))}$؛ ندرس تغيّر إشارة المشتقة حول القيم الحرجة." + extra_s, src)


# ---------- book ----------
gk = bimg(119, 70, 340, 290, 485, "b119_0")
Q("مسألة اليوم: من الشكل، الفترات الزمنية التي زادت فيها كتلة جسم عمران:", "$(0, 20)$ و$(30, 40)$", ["$(20, 30)$ و$(50, 80)$", "$(40, 50)$", "$(0, 40)$"], "يرتفع المنحنى في هاتين الفترتين.", B(119), gk)
Q("مسألة اليوم: من الشكل، الفترات الزمنية التي لم تتغيّر فيها كتلة جسم عمران:", "$(20, 30)$ و$(50, 80)$", ["$(0, 20)$ و$(30, 40)$", "$(40, 50)$", "$(50, 80)$ فقط"], "المنحنى أفقي.", B(119), gk)
Q("مسألة اليوم: من الشكل، الفترة الزمنية التي نقصت فيها كتلة جسم عمران:", "$(40, 50)$", ["$(30, 40)$", "$(50, 80)$", "$(20, 30)$"], "ينخفض المنحنى.", B(119), gk)
Q("النقطة الحرجة للاقتران هي نقطة على منحناه:", "تكون مشتقة الاقتران عندها صفرًا (مماس أفقي)", ["يقطع عندها المنحنى المحور $x$", "يقطع عندها المنحنى المحور $y$", "تكون قيمة الاقتران عندها صفرًا"], "$f'(c) = 0$", B(119))
critQ("f(x) = x^2 - 6x + 9", x**2 - 6 * x + 9, B(119))
critQ("f(x) = 6x^2 - 12x + 12", 6 * x**2 - 12 * x + 12, B(120))
critQ("h(x) = \\frac23 x^3 - 3x^2 + 4x + 3", S(2, 3) * x**3 - 3 * x**2 + 4 * x + 3, B(120))
Q("إذا كان $f'(x) > 0$ لكل $x$ في الفترة $I$ فإن $f$ في هذه الفترة:", "متزايد", ["متناقص", "ثابت", "له قيمة عظمى"], "إشارة المشتقة الموجبة تعني التزايد.", B(121))
Q("إذا كان $f'(x) < 0$ لكل $x$ في الفترة $I$ فإن $f$ في هذه الفترة:", "متناقص", ["متزايد", "ثابت", "له قيمة صغرى"], "إشارة المشتقة السالبة تعني التناقص.", B(121))
incQ("f(x) = 6x^2 - 6x + 12", 6 * x**2 - 6 * x + 12, B(123))
incQ("h(x) = x^3 - 3x^2 + 4x + 3", x**3 - 3 * x**2 + 4 * x + 3, B(123))
Q("تكون النقطة الحرجة نقطة عظمى محلية إذا تغيّرت إشارة المشتقة عندها:", "من الموجب إلى السالب", ["من السالب إلى الموجب", "لم تتغيّر", "من الصفر إلى الموجب"], "يتزايد المنحنى عن يسارها ويتناقص عن يمينها.", B(123))
Q("تكون النقطة الحرجة نقطة صغرى محلية إذا تغيّرت إشارة المشتقة عندها:", "من السالب إلى الموجب", ["من الموجب إلى السالب", "لم تتغيّر", "من الموجب إلى الصفر"], "يتناقص المنحنى عن يسارها ويتزايد عن يمينها.", B(123))
extQ("f(x) = \\frac43 x^3 + 5x^2 - 6x - 2", S(4, 3) * x**3 + 5 * x**2 - 6 * x - 2, B(124))
extQ("f(x) = x^3 - 3x^2 - 9x - 1", x**3 - 3 * x**2 - 9 * x - 1, B(124))
LQ("عدد الضفادع في بحيرة: $P(t) = 120t - 0.4t^2 + 1000$، $t$ بالأشهر. أكبر عدد يمكن أن تصل إليه الضفادع:", 10000, "$P'(t) = 120 - 0.8t = 0$ ← $t = 150$ ← $P(150) = 18000 - 9000 + 1000 = 10000$", B(126),
   extra=["$150$", "$19000$"], dne=False)
# exercises
for lab, f in [("f(x) = x^2 - 6x + 10", x**2 - 6 * x + 10), ("f(x) = 1 - 12x + 2x^2", 1 - 12 * x + 2 * x**2), ("f(x) = \\frac13 x^3 - x", x**3 / 3 - x), ("f(x) = \\frac13 x^3 - x^2", x**3 / 3 - x**2)]:
    critQ(lab, f, B(126))
for lab, f in [("f(x) = 4x + 3", 4 * x + 3), ("f(x) = 7 - 5x", 7 - 5 * x), ("f(x) = x^2 + 7", x**2 + 7), ("f(x) = x^2 - x", x**2 - x), ("f(x) = x^2 - 5x + 2", x**2 - 5 * x + 2),
               ("f(x) = 2x^3 - 3x^2", 2 * x**3 - 3 * x**2), ("f(x) = 3x^2(12 - 5x)", 3 * x**2 * (12 - 5 * x)), ("f(x) = (x - 2)^2", (x - 2)**2)]:
    incQ(lab, f, B(126))
for lab, f in [("y = x^3 + 6x^2 - 15x - 90", x**3 + 6 * x**2 - 15 * x - 90), ("f(x) = 2x^3 - 3x^2 - 36x", 2 * x**3 - 3 * x**2 - 36 * x), ("f(x) = x^4 - 2x^2", x**4 - 2 * x**2),
               ("y = \\frac23 x^3 - 8x^2 + 30x", S(2, 3) * x**3 - 8 * x**2 + 30 * x), ("f(x) = 16x^3 + 24x^2 + 3", 16 * x**3 + 24 * x**2 + 3), ("h(x) = -(x - 2)^2 + 1", -(x - 2)**2 + 1)]:
    extQ(lab, f, B(127))
LQ("حجم صندوق: $V(x) = 18x - \\frac23 x^3$. قيمة $x$ التي تجعل حجم الصندوق أكبر ما يمكن:", 3, "$V'(x) = 18 - 2x^2 = 0$ ← $x = 3$ (نرفض السالبة)، وتتغيّر الإشارة من موجب إلى سالب.", B(127), extra=["$36$", "$9$"], dne=False)
Q("إذا كان $y = ax^2 + bx + c$ يمر بالنقطتين $(0, -48)$ و$(6, 0)$، وله قيمة عظمى محلية عندما $x = 7$، فإن:", "$a = -1$، $b = 14$، $c = -48$", ["$a = 1$، $b = -14$، $c = -48$", "$a = -2$، $b = 28$، $c = -48$", "$a = -1$، $b = 14$، $c = 48$"],
  "$c = -48$، $y'(7) = 14a + b = 0$، $36a + 6b - 48 = 0$ ← $a = -1$، $b = 14$", B(127))
Q("إذا كان $y = x^3 + ax^2 + b$ فإن نقطة تقاطع منحناه مع المحور $y$:", "نقطة حرجة؛ لأن $y'(0) = 0$", ["ليست حرجة لأن $y(0) = b$", "نقطة حرجة فقط إذا كان $b = 0$", "نقطة حرجة فقط إذا كان $a = 0$"],
  "$y' = 3x^2 + 2ax$ ← $y'(0) = 0$", B(127))
Q("إذا كان $y = x^3 + ax^2 + b$ و$a > 0$ فإن النقطة $(0, b)$:", "نقطة صغرى محلية؛ لأن إشارة $y' = x(3x + 2a)$ تتغيّر حول 0 من سالب إلى موجب", ["نقطة عظمى محلية", "ليست نقطة قصوى", "نقطة صغرى فقط إذا $b > 0$"],
  "للقيم $-\\frac{2a}{3} < x < 0$ تكون $y' < 0$، ولـ $x > 0$ تكون $y' > 0$.", B(127))
Q("إذا كانت $(2, -7)$ نقطة حرجة للاقتران $f(x) = ax^2 - 4x + c$ فإن:", "$a = 1$، $c = -3$", ["$a = 2$، $c = -7$", "$a = 1$، $c = 3$", "$a = -1$، $c = 5$"], "$f'(2) = 4a - 4 = 0$ ← $a = 1$؛ $f(2) = 4 - 8 + c = -7$ ← $c = -3$", B(127))

# ---------- workbook p49 ----------
for lab, f in [("f(x) = x^2 - 8x", x**2 - 8 * x), ("f(x) = 3x^2 + 6x + 4", 3 * x**2 + 6 * x + 4), ("f(x) = x^3 - 6x^2 + 6", x**3 - 6 * x**2 + 6), ("f(x) = 12x - x^3", 12 * x - x**3),
               ("f(x) = x^3 - 2x^2 + x + 5", x**3 - 2 * x**2 + x + 5), ("f(x) = x^3 - 6x^2 + 9x + 1", x**3 - 6 * x**2 + 9 * x + 1)]:
    critQ(lab, f, W(49))
for lab, f in [("f(x) = 2x^2 - 4x", 2 * x**2 - 4 * x), ("f(x) = \\frac13 x^3 - x^2 - 3x + 5", x**3 / 3 - x**2 - 3 * x + 5), ("f(x) = x^3 - 12x^2 + 45x", x**3 - 12 * x**2 + 45 * x),
               ("f(x) = 4x - \\frac13 x^3", 4 * x - x**3 / 3)]:
    incQ(lab, f, W(49))
    extQ(lab, f, W(49))
LQ("إذا كان للاقتران $y = x^3 + kx^2 - 8x + 3$ قيمة عظمى محلية عندما $x = -2$ فإن قيمة الثابت $k$:", 1, "$y'(-2) = 12 - 4k - 8 = 0$ ← $k = 1$", W(49), dne=False)
Q("من الشكل، $A$ نقطة عظمى محلية و$B(3, 0)$ نقطة صغرى محلية للاقتران $f(x) = x^3 - 6x^2 + 9x$. إحداثيا $A$:", "$(1, 4)$", ["$(2, 2)$", "$(1, 3)$", "$(0, 0)$"],
  "$f'(x) = 3(x - 1)(x - 3)$ ← $x = 1$، $f(1) = 1 - 6 + 9 = 4$", W(49), wimg(49, 50, 805, 280, 975, "w49_12"))

# ---------- generated ----------
for _ in range(14):
    r1, r2 = sorted(R.sample(range(-4, 5), 2))
    k = R.choice([1, 1, 2, -1])
    f = sp.expand(k * sp.integrate((x - r1) * (x - r2), x) * 3) + R.randint(-5, 5)
    f = sp.expand(f)
    if _ % 3 == 0:
        critQ(f"f(x) = {sp.latex(f)}", f, "توليد")
    elif _ % 3 == 1:
        incQ(f"f(x) = {sp.latex(f)}", f, "توليد")
    else:
        extQ(f"f(x) = {sp.latex(f)}", f, "توليد")
for _ in range(5):
    a = R.choice([1, -1, 2, -2, 3])
    v = R.randint(-4, 4)
    f = sp.expand(a * (x - v)**2 + R.randint(-6, 6))
    extQ(f"f(x) = {sp.latex(f)}", f, "توليد")
