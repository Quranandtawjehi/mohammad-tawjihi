from lib import *
import sympy as sp

lesson(1, 3)
x = sp.symbols("x")
B = lambda p: f"كتاب الطالب ص{p}"
W = lambda p: f"كتاب التمارين ص{p}"
L = lambda e: sp.latex(sp.expand(e)) if not isinstance(e, str) else e


def P(s):
    return sp.sympify(s.replace("^", "**"), locals={"x": x})


def tex(s):
    return m(L(P(s)))


def divq(num, den, src, extra=""):
    n, d = P(num), P(den)
    q, r = sp.div(n, d, x)
    good = f"الناتج ${L(q)}$، الباقي ${L(r)}$"
    q2 = sp.expand(q + 1)
    w = [f"الناتج ${L(q)}$، الباقي ${L(-r) if r != 0 else 1}$",
         f"الناتج ${L(q2)}$، الباقي ${L(r)}$",
         f"الناتج ${L(sp.expand(q - x))}$، الباقي ${L(r + 2)}$"]
    Q(f"ناتج القسمة والباقي: $({L(n)}) \\div ({L(d)})${extra}", good, w,
      f"باستعمال طريقة الجدول (أو القسمة الطويلة): $({L(n)}) = ({L(d)})({L(q)}) + ({L(r)})$", src)


def remq(f, h, src):
    fp, hp = P(f), P(h)
    c = sp.solve(hp, x)[0]
    r = fp.subs(x, c)
    Q(f"باقي قسمة $f(x) = {L(fp)}$ على $h(x) = {L(hp)}$:", m(sp.latex(r)),
      [m(sp.latex(v)) for v in [fp.subs(x, -c), r + 1, -r if r != 0 else 2, fp.subs(x, 0)] if v != r],
      f"بحسب نظرية الباقي، الباقي $= f({sp.latex(c)}) = {sp.latex(r)}$", src)


def fact(f, src):
    fp = P(f)
    fa = sp.factor(fp)
    good = m(sp.latex(fa))
    roots = sp.roots(sp.Poly(fp, x))
    ws = []
    lc = sp.Poly(fp, x).LC()
    rr = [r for r in roots if r.is_rational]
    # sign-flipped roots
    alt = lc * sp.prod([(x + r) ** k for r, k in roots.items()]) if len(rr) == len(roots) else None
    if alt is not None:
        ws.append(m(sp.latex(sp.factor(alt))))
    ws.append(m(sp.latex(sp.factor(fp + 2 * x))) if sp.factor(fp + 2 * x) != fp + 2 * x else m(sp.latex(sp.factor(sp.expand(fp - fp.subs(x, 0) + 0)))))
    rl = list(roots)
    ws.append(m(sp.latex(sp.factor(lc * sp.prod([(x - r - 1) for r in rl])))))
    ws.append(m(sp.latex(sp.factor(lc * sp.prod([(x - 2 * r) for r in rl])))))
    Q(f"التحليل الكامل للاقتران $f(x) = {L(fp)}$:", good, ws,
      f"نجد صفرًا نسبيًّا بالتعويض من بين الأصفار المحتملة، ثم نقسم ونحلل الناتج: $f(x) = {sp.latex(fa)}$", src)


def solq(lhs, src, rhs="0"):
    e = sp.expand(P(lhs) - P(rhs))
    sols = sorted(sp.solve(e, x), key=lambda v: float(v))
    good = m("\\{" + ", ".join(sp.latex(s) for s in sols) + "\\}")
    w1 = m("\\{" + ", ".join(sp.latex(-s) for s in sols) + "\\}")
    w2 = m("\\{" + ", ".join(sp.latex(s) for s in sols[:-1]) + "\\}") if len(sols) > 1 else m("\\{0\\}")
    w3 = m("\\{" + ", ".join(sp.latex(s + 1) for s in sols) + "\\}")
    eq = f"{L(P(lhs))} = {L(P(rhs))}"
    Q(f"مجموعة حل المعادلة ${eq}$:", good, [w1, w2, w3],
      f"نكتب المعادلة على الصورة $P(x) = 0$: ${L(e)} = 0$، نجد صفرًا نسبيًّا، نقسم، ثم نحلل: ${sp.latex(sp.factor(e))} = 0$", src)


def zeros(f, src):
    fp = P(f)
    sols = sorted(sp.solve(fp, x), key=lambda v: float(v))
    good = m(", ".join(sp.latex(s) for s in sols))
    Q(f"جميع أصفار كثير الحدود ${L(fp)}$:", good,
      [m(", ".join(sp.latex(-s) for s in sols)), m(", ".join(sp.latex(s) for s in sols[1:])) if len(sols) > 1 else m("0"),
       m(", ".join(sp.latex(2 * s) for s in sols))],
      f"بتحليل كثير الحدود: ${sp.latex(sp.factor(fp))}$", src)


# --- book ---
Q("صندوق شاحنة أبعاده بالأمتار: $x$، $x^2 + 6x - 19$، $2$. قيمة $x$ التي تجعل حجمه $48\\,m^3$:", "$x = 3$", ["$x = 2$", "$x = 4$", "$x = -8$"],
  "$2x(x^2 + 6x - 19) = 48$ ← $x^3 + 6x^2 - 19x - 24 = 0$ ← $(x - 3)(x + 1)(x + 8) = 0$، والطول موجب فـ $x = 3$.", B(26))
divq("x^3+2*x^2-11*x-12", "x+4", B(26))
divq("9*x^3-x+3", "3*x-2", B(27))
divq("x^3+6*x^2-9*x-14", "x+1", B(28))
divq("2*x^3-x^2+3", "x-3", B(28))
divq("2*x^3-7*x^2+5", "x-3", B(29))
for f, h in [("x^3+7*x^2-6*x+2", "x-3"), ("2*x^4-5*x^2-4*x+9", "x+2"), ("2*x^3-4*x^2-2*x+1", "2*x-1")]:
    remq(f, h, B(30))
for f, h in [("4*x^4-7*x^3+5*x^2+2", "x-1"), ("3*x^3+8*x^2-3*x-6", "x+3"), ("-2*x^3-5*x^2+10*x+9", "2*x+8")]:
    remq(f, h, B(31))
Q("إذا كان $P(x) = x^3 + 6x^2 + 5x - 12$ فإن $(x + 4)$ عامل من عوامله لأن:", "$P(-4) = 0$", ["$P(4) = 0$", "$P(0) = -12$", "$P(-4) = -12$"],
  "$P(-4) = -64 + 96 - 20 - 12 = 0$", B(31))
fact("x^3+6*x^2+5*x-12", B(32))
Q("إذا كان $P(x) = x^3 - 2x^2 - 13x - 10$ فإن $P(5)$ يساوي:", "$0$، إذن $(x - 5)$ عامل", ["$10$، إذن $(x - 5)$ ليس عاملًا", "$0$، إذن $(x + 5)$ عامل", "$-20$"],
  "$P(5) = 125 - 50 - 65 - 10 = 0$", B(32))
fact("x^3-2*x^2-13*x-10", B(32))
Q("أصفار كثير الحدود $Q(x)$ الممثّل بيانيًّا في الشكل:", "$-3, 0, 1, 5$", ["$-3, 1, 5$", "$3, 0, -1, -5$", "$0, 20$"],
  "أصفار كثير الحدود هي الإحداثيات $x$ لنقاط تقاطع المنحنى مع المحور $x$.", B(32), bimg(32, 78, 722, 258, 902, "b32"))
Q("الأصفار النسبية المحتملة لكثير الحدود $P(x) = 2x^3 + x^2 - 13x + 6$:",
  "$\\pm1, \\pm2, \\pm3, \\pm6, \\pm\\frac12, \\pm\\frac32$", ["$\\pm1, \\pm2, \\pm3, \\pm6$", "$\\pm1, \\pm2, \\pm\\frac12$", "$\\pm1, \\pm2, \\pm3, \\pm6, \\pm\\frac13, \\pm\\frac23$"],
  "$\\frac{p}{q}$: $p$ من عوامل 6، و$q$ من عوامل 2.", B(33))
zeros("2*x^3+x^2-13*x+6", B(34))
zeros("x^3-3*x+2", B(34))
Q("عدد أصفار كثير حدود من الدرجة $n$:", "أقل من أو يساوي $n$", ["يساوي $n$ دائمًا", "أكبر من $n$", "يساوي $n + 1$"],
  "كثير الحدود من الدرجة $n$ له على الأكثر $n$ من العوامل الخطية، فعدد أصفاره $\\le n$.", B(33))
zeros("5*x^3-x^2-5*x+1", B(35))
zeros("x^4+6*x^3+7*x^2-6*x-8", B(35))
solq("x^3-x^2-14*x+24", B(36))
solq("x^3-x^2-9*x+9", B(37))
solq("x^3+3*x^2-4", B(37))
divq("6*x^4-5*x^3+8*x^2-7*x-12", "3*x-4", B(37))
divq("2*x^5-5*x^4+9*x^2-10*x+15", "1-2*x", B(37))
remq("8*x^4+2*x^3-53*x^2+37*x-6", "x+1", B(37))
remq("4*x^3+2*x^2-6*x-8", "3*x+4", B(37))
Q("لبيان أن $(x + 7)$ عامل من عوامل $f(x) = x^3 - 37x + 84$ نحسب:", "$f(-7) = 0$", ["$f(7) = 0$", "$f(-7) = 84$", "$f(0) = 84$"],
  "$f(-7) = -343 + 259 + 84 = 0$", B(37))
Q("لبيان أن $(2x - 3)$ عامل من عوامل $f(x) = 2x^3 - 5x^2 - x + 6$ نحسب:", "$f\\left(\\frac32\\right) = 0$", ["$f(3) = 0$", "$f\\left(-\\frac32\\right) = 0$", "$f(2) = 0$"],
  "$f(\\frac32) = \\frac{27}{4} - \\frac{45}{4} - \\frac32 + 6 = 0$", B(37))
for f in ["x^3+3*x^2-13*x-15", "x^4-7*x^3+13*x^2+3*x-18", "2*x^3-13*x^2+17*x+12", "3*x^3-18*x^2+2*x-12"]:
    fact(f, B(37))
solq("x^3-4*x^2-7*x+10", B(37))
solq("5*x^3-15*x^2-47*x-15", B(37), "2*x^3-10*x^2")
solq("3*x^3+3*x^2-14*x-8", B(37))
solq("6*x^3-13*x^2+x+2", B(37))
zeros("4*x^3-20*x+16", B(38))
zeros("4*x^3-12*x^2-x+15", B(38))
Q("إذا كان $x = 4$ و$x = 1$ حلّين للمعادلة $x^3 - 3x^2 + ax + b = 0$ فإن الحل الثالث:", "$x = -2$", ["$x = 2$", "$x = -3$", "$x = 3$"],
  "$f(4) = 0$: $16 + 4a + b = 0$، و$f(1) = 0$: $-2 + a + b = 0$ ← $a = -6, b = 8$. $x^3 - 3x^2 - 6x + 8 = (x-1)(x-4)(x+2)$", B(38))
Q("إذا كان باقي قسمة $f(x) = x^3 + ax^2 + x + 5$ على $x - 1$ يساوي مثلي باقي قسمته على $x + 1$ فإن $a$ تساوي:", "$1$", ["$-1$", "$3$", "$2$"],
  "$f(1) = a + 7$ و$f(-1) = a + 3$. $a + 7 = 2(a + 3)$ ← $a = 1$", B(38))
Q("إذا كان $f(x) = ax^3 + bx^2 - 9x - 9$ و$(x - 3)$ عامل منه، وباقي قسمته على $x - 2$ يساوي $-15$، فإن:", "$a = 1, b = 1$",
  ["$a = 2, b = -1$", "$a = 1, b = -1$", "$a = -1, b = 7$"],
  "$f(3) = 0$ ← $3a + b = 4$، و$f(2) = -15$ ← $2a + b = 3$. بالطرح: $a = 1$، $b = 1$.", B(38))
Q("اقتران من الدرجة الثالثة أحد عوامله $(x - 3)$ وباقي قسمته على $(x + 1)$ يساوي $-8$:", "$f(x) = (x - 3)(x^2 + 1)$",
  ["$f(x) = (x - 3)(x^2 + 2)$", "$f(x) = (x + 3)(x^2 + 1)$", "$f(x) = (x - 3)(x + 1)^2$"],
  "$f(-1) = (-4)(1 + 1) = -8$ ✓ (توجد اقترانات أخرى صحيحة، وهذا أحدها).", B(38))
Q("أخطأت سهام في الأصفار النسبية المحتملة لـ $f(x) = -8x^6 + 7x^5 - 3x^4 + 45x^3 - 1500x^2 + 16x$ حين كتبت $\\pm\\frac1{16}$. الصواب:",
  "نخرج $x$ عاملًا مشتركًا فيكون $0$ صفرًا، والأصفار المحتملة للباقي: $\\pm1, \\pm2, \\pm4, \\pm8, \\pm16, \\pm\\frac12, \\pm\\frac14, \\pm\\frac18$",
  ["الأصفار المحتملة: $\\pm1, \\pm\\frac12, \\pm\\frac14, \\pm\\frac18$ فقط", "لا يوجد أصفار نسبية محتملة لأن الحد الثابت صفر",
   "الأصفار المحتملة: $\\pm1, \\pm2, \\pm4, \\pm8, \\pm16$ فقط"],
  "الحد الثابت بعد إخراج $x$ هو $16$ (عوامله $1,2,4,8,16$) والمعامل الرئيس $-8$ (عوامله $1,2,4,8$)، فالعدد $16$ يكون في البسط لا المقام.", B(38))
Q("باقي قسمة $f(x)$ على $(x - 3)$ يساوي 4، وعلى $(x + 2)$ يساوي 9. باقي قسمة $f(x)$ على $(x - 3)(x + 2)$:", "$-x + 7$",
  ["$x + 7$", "$13$", "$-x + 13$"],
  "الباقي $ax + b$: $3a + b = 4$، $-2a + b = 9$ ← $a = -1$، $b = 7$.", B(38))

# --- workbook ---
divq("6*x^3-7*x^2+6*x+45", "2*x+3", W(22))
divq("3*x^4+x^3-9*x^2-8*x+9", "x-2", W(22))
Q("إذا كان باقي قسمة $f(x) = 2x^3 - x^2 + ax + 6$ على $h(x) = x + 2$ يساوي $-4$ فإن $a$:", "$-5$", ["$5$", "$-9$", "$3$"],
  "$f(-2) = -16 - 4 - 2a + 6 = -14 - 2a = -4$ ← $a = -5$", W(22))
Q("متوازي مستطيلات أبعاده $x$، $x + 1$، $x + 5$ وحجمه $180\\,cm^3$. أبعاده:", "$4, 5, 9$", ["$3, 4, 8$", "$5, 6, 10$", "$2, 3, 7$"],
  "$x(x+1)(x+5) = 180$ ← $x^3 + 6x^2 + 5x - 180 = 0$، و$x = 4$ صفر لأن $64 + 96 + 20 - 180 = 0$.", W(22))
Q("إذا كان باقي قسمة $f(x) = ax^3 + bx^2 + bx + 3$ على $x - 1$ يساوي 4، و$(x + 1)$ عامل من عوامله، فإن:", "$a = 3, b = -1$",
  ["$a = -3, b = 2$", "$a = 1, b = 0$", "$a = 3, b = 1$"],
  "$f(-1) = -a + b - b + 3 = 0$ ← $a = 3$. $f(1) = a + 2b + 3 = 4$ ← $b = -1$", W(22))
fact("3*x^3+14*x^2-7*x-10", W(22))
fact("2*x^4+x^3-5*x^2+2*x", W(22))
solq("3*x^3-4*x^2-6*x+4", W(22))
solq("2*x^3+5*x^2-16*x-36", W(22))

# --- generated ---
seen = set()
cnt = 0
while cnt < 40:
    rs = [R.randint(-5, 5) for _ in range(3)]
    a = R.choice([1, 1, 1, 2, -1])
    f = sp.expand(a * sp.prod([x - r for r in rs]) + R.choice([0, 0, 0, R.randint(-6, 6)]))
    if f.subs(x, 0) == 0 or str(f) in seen:
        continue
    seen.add(str(f))
    kind = cnt % 5
    if kind == 0:
        c = R.choice([-3, -2, -1, 1, 2, 3])
        hp = x - c
        r = f.subs(x, c)
        Q(f"باقي قسمة $f(x) = {L(f)}$ على $({L(hp)})$:", m(sp.latex(r)),
          [m(sp.latex(v)) for v in [f.subs(x, -c), r + 2, -r if r else 3, f.subs(x, 0)] if v != r],
          f"$f({c}) = {sp.latex(r)}$ بحسب نظرية الباقي.")
    elif kind == 1:
        if len(set(rs)) < 3 or f != sp.expand(a * sp.prod([x - r for r in rs])) or 0 in rs:
            continue
        r0 = rs[0]
        cands = [x - r0, x + r0, x - r0 - 1, x - 2 * r0 if r0 != 0 else x + 7]
        nonf = [cc for cc in cands[1:] if f.subs(x, sp.solve(cc, x)[0]) != 0]
        if len(nonf) < 3:
            continue
        Q(f"أيّ مما يأتي عامل من عوامل $f(x) = {L(f)}$؟", m(f"({L(x - r0)})"), [m(f"({L(cc)})") for cc in nonf],
          f"$f({r0}) = 0$، إذن $({L(x - r0)})$ عامل بحسب نظرية العوامل.")
    elif kind == 2:
        if f != sp.expand(a * sp.prod([x - r for r in rs])):
            continue
        sols = sorted(set(rs))
        good = m("\\{" + ", ".join(map(str, sols)) + "\\}")
        Q(f"مجموعة حل المعادلة ${L(f)} = 0$:", good,
          [m("\\{" + ", ".join(str(-s) for s in sorted(set(rs), reverse=True)) + "\\}"), m("\\{" + ", ".join(str(s + 1) for s in sols) + "\\}"),
           m("\\{" + ", ".join(str(s) for s in sols[1:]) + "\\}") if len(sols) > 1 else m("\\{0\\}")],
          f"الأصفار النسبية المحتملة من عوامل الحد الثابت؛ بالتجريب والقسمة: ${sp.latex(sp.factor(f))} = 0$")
    elif kind == 3:
        c = R.choice([-2, -1, 1, 2, 3])
        q, r = sp.div(f, x - c, x)
        Q(f"ناتج قسمة $f(x) = {L(f)}$ على $({L(x - c)})$:", m(L(q)),
          [m(L(sp.expand(q + x))), m(L(sp.div(f, x + c, x)[0])), m(L(sp.expand(q - 1)))],
          f"بطريقة الجدول: الناتج ${L(q)}$ والباقي ${sp.latex(r)}$.")
    else:
        k = R.choice([-4, -3, -2, 2, 3, 5])
        c = R.choice([-2, -1, 1, 2])
        rem = R.randint(-10, 10)
        g = sp.expand(f - f.coeff(x, 1) * x)
        # g + k*x ... find coefficient a such that (g + a x) at c equals rem: a = (rem - g(c))/c
        aval = sp.Rational(rem - g.subs(x, c), c)
        if aval.q != 1:
            continue
        tsym = sp.Symbol("a")
        Q(f"إذا كان باقي قسمة $f(x) = {L(g)} + ax$ على $({L(x - c)})$ يساوي ${rem}$ فإن قيمة $a$:", m(sp.latex(aval)),
          [m(sp.latex(v)) for v in [-aval, aval + 1, aval - 2, aval * 2] if v != aval],
          f"$f({c}) = {sp.latex(g.subs(x, c))} + ({c})a = {rem}$ ← $a = {sp.latex(aval)}$")
    cnt += 1

# rational zeros candidates
for lc, c0 in [(1, 12), (3, 4), (2, 9), (1, -8), (4, 6), (5, 2)]:
    def facs(n):
        return [d for d in range(1, abs(n) + 1) if n % d == 0]
    cands = sorted({sp.Rational(p, q) for p in facs(c0) for q in facs(lc)}, key=float)
    good = m(", ".join(f"\\pm{sp.latex(c)}" for c in cands))
    inv = sorted({sp.Rational(q, p) for p in facs(c0) for q in facs(lc)}, key=float)
    w1 = m(", ".join(f"\\pm{sp.latex(c)}" for c in inv))
    w2 = m(", ".join(f"\\pm{d}" for d in facs(c0)))
    w3 = m(", ".join(f"\\pm{d}" for d in facs(lc) + [abs(c0) + 1]))
    poly = f"{'' if lc == 1 else lc}x^3 - 2x^2 + x {'+' if c0 > 0 else '-'} {abs(c0)}"
    if w2 == good:
        w2 = m(", ".join(f"\\pm{d}" for d in facs(c0)[:-1]))
    Q(f"الأصفار النسبية المحتملة لكثير الحدود $P(x) = {poly}$:", good, [w1, w2, w3],
      f"$\\frac{{p}}{{q}}$ حيث $p$ من عوامل الحد الثابت ${abs(c0)}$ و$q$ من عوامل المعامل الرئيس ${lc}$.")
Q("درجة ناتج قسمة كثير حدود من الدرجة 5 على كثير حدود من الدرجة 2:", "$3$", ["$2$", "$7$", "$\\frac52$"], "الدرجة = الفرق بين الدرجتين $5 - 2 = 3$")
Q("عند قسمة كثير حدود على $(x - c)$ يكون الباقي:", "عددًا ثابتًا", ["من الدرجة الأولى", "صفرًا دائمًا", "من الدرجة الثانية"], "درجة الباقي أقل من درجة المقسوم عليه (1)، فالباقي ثابت.")
Q("باقي قسمة $P(x)$ على $(ax - b)$ حيث $a \\ne 0$ يساوي:", "$P\\left(\\frac{b}{a}\\right)$", ["$P\\left(\\frac{a}{b}\\right)$", "$P(b)$", "$P\\left(-\\frac{b}{a}\\right)$"], "نظرية الباقي بصورتها العامة.")
Q("إذا كان $f(x) = Q(x)h(x) + R(x)$ ناتج قسمة $f(x)$ على $h(x)$ فإن:", "درجة $R(x)$ أقل من درجة $h(x)$",
  ["درجة $R(x)$ تساوي درجة $h(x)$", "درجة $Q(x)$ تساوي درجة $f(x)$", "$R(x)$ لا يمكن أن يساوي صفرًا"], "تتوقف القسمة عندما تصبح درجة الباقي أقل من درجة المقسوم عليه.")
