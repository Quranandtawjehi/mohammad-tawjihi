from lib import *
import sympy as sp

lesson(1, 4)
x, t = sp.symbols("x t")
B = lambda p: f"كتاب الطالب ص{p}"
W = lambda p: f"كتاب التمارين ص{p}"


def P(s):
    return sp.sympify(s.replace("^", "**"), locals={"x": x})


def ltx_sum(terms):
    out = ""
    for i, tm in enumerate(terms):
        s = sp.latex(tm)
        if i == 0:
            out = s
        elif s.startswith("-"):
            out += " - " + s[1:].strip()
        else:
            out += " + " + s
    return out


def split(e):
    poly, fr = [], []
    for tm in sp.Add.make_args(e):
        n, d = sp.fraction(sp.together(tm))
        if d.has(x):
            fr.append((n, d))
        else:
            poly.append(tm)
    return poly, fr


def build(poly, fr):
    terms = list(poly) + [sp.Mul(n, sp.Pow(d, -1), evaluate=False) if False else n / d for n, d in fr]
    return terms


def render(poly, fr):
    parts = [sp.latex(p) for p in poly]
    for n, d in fr:
        nn = sp.expand(n)
        neg = False
        if nn.is_number and nn < 0:
            neg, nn = True, -nn
        s = f"\\frac{{{sp.latex(nn)}}}{{{sp.latex(d)}}}"
        parts.append(("-" if neg else "") + s)
    out = parts[0]
    for p in parts[1:]:
        out += (" - " + p[1:]) if p.startswith("-") else (" + " + p)
    return out


def pf(expr, src, q=None, img=None):
    e = P(expr)
    a = sp.apart(sp.together(e), x)
    poly, fr = split(a)
    good = m(render(poly, fr))
    ws = []
    f1 = [(-fr[0][0], fr[0][1])] + fr[1:]
    ws.append(m(render(poly, f1)))
    if len(fr) >= 2 and fr[0][0] != fr[1][0]:
        f2 = [(fr[1][0], fr[0][1]), (fr[0][0], fr[1][1])] + fr[2:]
        ws.append(m(render(poly, f2)))
    f3 = fr[:-1] + [(sp.expand(fr[-1][0] + 1), fr[-1][1])]
    ws.append(m(render(poly, f3)))
    f4 = fr[:-1] + [(sp.expand(-fr[-1][0]), fr[-1][1])]
    ws.append(m(render(poly, f4)))
    if poly:
        ws.append(m(render([p + 1 for p in poly], fr)))
    num, den = sp.fraction(sp.together(e))
    Q(q or f"تجزئة المقدار $\\dfrac{{{sp.latex(sp.expand(num))}}}{{{sp.latex(den)}}}$ إلى كسور جزئية:", good, ws,
      f"نحلل المقام{' بعد القسمة الطويلة لأن درجة البسط لا تقل عن درجة المقام' if poly else ''}، ونكتب كسرًا جزئيًّا لكل عامل، ثم نضرب في (م.م.أ) ونعوّض أصفار المقام لإيجاد الثوابت: ${render(poly, fr)}$",
      src, img)


# --- book ---
Q("هل يمكن كتابة $v = \\dfrac{t^2 - 5t + 6}{(t + 2)(t^2 - 1)}$ في صورة مجموع مقدارين أحدهما مقامه $(t + 2)$ والآخر مقامه $(t^2 - 1)$؟",
  "نعم: $v = \\dfrac{20/3}{t + 2} + \\dfrac{-\\frac{17}{3}t + \\frac{19}{3}}{t^2 - 1}$",
  ["لا يمكن ذلك", "نعم: $v = \\dfrac{20/3}{t + 2} + \\dfrac{\\frac{17}{3}t - \\frac{19}{3}}{t^2 - 1}$", "نعم: $v = \\dfrac{2}{t + 2} + \\dfrac{-t + 3}{t^2 - 1}$"],
  "$t^2 - 5t + 6 = A(t^2 - 1) + (Bt + C)(t + 2)$. عند $t = -2$: $20 = 3A$ ← $A = \\frac{20}{3}$. معامل $t^2$: $A + B = 1$ ← $B = -\\frac{17}{3}$. الحد الثابت: $-A + 2C = 6$ ← $C = \\frac{19}{3}$.",
  B(39))
pf("(2*x-13)/(x**2-x-2)", B(41))
pf("x/(x**2-5*x+6)", B(42))
pf("(x+10)/(x**2+2*x-8)", B(42))
pf("(x**2-3*x+16)/(x**3+x**2+9*x+9)", B(43))
pf("(11*x-7)/(x**3-2*x**2-2*x-3)", B(44))
pf("(2*x**2+13*x+6)/(x**2+6*x-16)", B(44))
pf("(3*x**2+12*x+4)/(x**2+x)", B(46))
for e in ["(2*x-5)/((x+2)*(x+3))", "(2*x+22)/(x**2+2*x)", "(4*x-30)/(x**2-8*x+15)", "(6*x**2-7*x+10)/((x-2)*(x**2+1))",
          "x/(8*x**2-10*x+3)", "(7*x-3)/(x**2-2*x-8)", "(x-3)/(x**3+3*x)", "(x**2+2*x+40)/(x**3-125)",
          "(x**3+12*x**2+33*x+2)/(x**2+8*x+15)", "(x**3-2*x**2+1)/(x**2-2*x)", "(x**5-2*x**4+x**3+x+5)/(x**3-2*x**2+x-2)",
          "(9*x**2-9*x+6)/(2*x**3-x**2-8*x+4)"]:
    pf(e, B(46))
Q("المقدار $\\dfrac{1}{x^2 - a^2}$ حيث $a \\ne 0$ يساوي:", "$\\dfrac{1}{2a(x - a)} - \\dfrac{1}{2a(x + a)}$",
  ["$\\dfrac{1}{2a(x + a)} - \\dfrac{1}{2a(x - a)}$", "$\\dfrac{1}{x - a} - \\dfrac{1}{x + a}$", "$\\dfrac{1}{a(x - a)} + \\dfrac{1}{a(x + a)}$"],
  "$1 = A(x + a) + B(x - a)$: عند $x = a$: $A = \\frac1{2a}$، وعند $x = -a$: $B = -\\frac1{2a}$.", B(47))
pf("2000*(4-3*x)/((11-7*x)*(7-4*x))", B(47), "تجزئة اقتران درجة حرارة العادم $R(x) = \\dfrac{2000(4 - 3x)}{(11 - 7x)(7 - 4x)}$:")
Q("بدأت رنيم تجزئة $\\dfrac{x^2 + 3x + 1}{(x + 3)(x - 2)}$ بكتابته $\\dfrac{A}{x + 3} + \\dfrac{B}{x - 2}$. خطؤها والتجزئة الصحيحة:",
  "درجة البسط تساوي درجة المقام فيجب القسمة أولًا: $1 - \\dfrac{1/5}{x + 3} + \\dfrac{11/5}{x - 2}$",
  ["لا يوجد خطأ: $\\dfrac{-1/5}{x + 3} + \\dfrac{11/5}{x - 2}$", "يجب كتابة $\\dfrac{Ax + B}{x + 3}$: $\\dfrac{x}{x + 3} + \\dfrac{1}{x - 2}$",
   "درجة البسط تساوي درجة المقام فيجب القسمة أولًا: $1 + \\dfrac{1/5}{x + 3} - \\dfrac{11/5}{x - 2}$"],
  "$\\dfrac{x^2 + 3x + 1}{x^2 + x - 6} = 1 + \\dfrac{2x + 7}{(x + 3)(x - 2)}$، ثم $2x + 7 = A(x - 2) + B(x + 3)$: $A = -\\frac15$، $B = \\frac{11}{5}$", B(47))
pf("(3*x**3+12*x-20)/(x**3-4*x**2+8*x-8)", B(47))
pf("(x-3)**2/(x**3-16*x)", B(47))
Q("إذا كان $\\dfrac{ax + b}{x^2 - 1} = \\dfrac{A}{x - 1} + \\dfrac{B}{x + 1}$ فإن:", "$A = \\frac{a + b}{2}$، $B = \\frac{a - b}{2}$",
  ["$A = \\frac{a - b}{2}$، $B = \\frac{a + b}{2}$", "$A = a + b$، $B = a - b$", "$A = \\frac{a + b}{2}$، $B = \\frac{b - a}{2}$"],
  "$ax + b = A(x + 1) + B(x - 1)$. عند $x = 1$: $a + b = 2A$. عند $x = -1$: $-a + b = -2B$.", B(47))

# --- workbook ---
for e in ["(x-17)/((x+1)*(x-5))", "(x**2+x-2)/((2*x-1)*(x**2+1))", "(5*x-1)/(2*x**2-5*x-3)", "(9-5*x)/(x**3-4*x**2+3*x)",
          "(36+5*x)/(16-x**2)", "(8*x+3)/(x**2-3*x)", "(5*x**2+2)/((x**2+3)*(1-2*x))", "24/((2*x**2+x+5)*(x-1))",
          "(6*x**2+8*x-7)/(2*x**2+3*x-5)", "(x**3-3*x**2-3*x+12)/(x**2-3*x+2)"]:
    pf(e, W(23))
Q("تجزئة $\\dfrac{1}{x^2 - ax - bx + ab}$ حيث $a \\ne b$:", "$\\dfrac{1}{(a - b)(x - a)} - \\dfrac{1}{(a - b)(x - b)}$",
  ["$\\dfrac{1}{(a - b)(x - b)} - \\dfrac{1}{(a - b)(x - a)}$", "$\\dfrac{1}{x - a} - \\dfrac{1}{x - b}$", "$\\dfrac{1}{(a + b)(x - a)} + \\dfrac{1}{(a + b)(x - b)}$"],
  "المقام $(x - a)(x - b)$. عند $x = a$: $A = \\frac{1}{a - b}$، وعند $x = b$: $B = \\frac{1}{b - a}$.", W(23))
Q("تجزئة $\\dfrac{ax + b}{x^2 - c^2}$ حيث $c \\ne 0$:", "$\\dfrac{ac + b}{2c(x - c)} + \\dfrac{ac - b}{2c(x + c)}$",
  ["$\\dfrac{ac - b}{2c(x - c)} + \\dfrac{ac + b}{2c(x + c)}$", "$\\dfrac{a}{x - c} + \\dfrac{b}{x + c}$", "$\\dfrac{ac + b}{c(x - c)} - \\dfrac{ac - b}{c(x + c)}$"],
  "$ax + b = A(x + c) + B(x - c)$: عند $x = c$: $A = \\frac{ac + b}{2c}$، وعند $x = -c$: $B = \\frac{ac - b}{2c}$.", W(23))
Q("باستعمال $\\dfrac{2}{x(x + 2)} = \\dfrac1x - \\dfrac1{x + 2}$، قيمة المجموع $\\dfrac{2}{1 \\times 3} + \\dfrac{2}{3 \\times 5} + \\dots + \\dfrac{2}{11 \\times 13}$:",
  "$\\frac{12}{13}$", ["$\\frac{1}{13}$", "$\\frac{6}{13}$", "$\\frac{14}{13}$"],
  "المجموع متداخل: $(1 - \\frac13) + (\\frac13 - \\frac15) + \\dots + (\\frac1{11} - \\frac1{13}) = 1 - \\frac1{13} = \\frac{12}{13}$", W(23))

# --- generated ---
seen = set()
c = 0
while c < 30:
    r1, r2 = R.sample([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6], 2)
    A, Bc = R.choice([-4, -3, -2, -1, 1, 2, 3, 5]), R.choice([-3, -2, -1, 1, 2, 4, 6])
    kind = c % 3
    if kind == 0:
        e = A / (x - r1) + Bc / (x - r2)
    elif kind == 1:
        r3 = R.choice([v for v in [-3, -1, 0, 2, 7] if v not in (r1, r2)])
        Cc = R.choice([-2, 1, 3])
        e = A / (x - r1) + Bc / (x - r2) + Cc / (x - r3)
    else:
        k = R.choice([1, 4, 9, 2])
        e = A / (x - r1) + (Bc * x + R.choice([-2, 0, 1, 3])) / (x ** 2 + k)
    n, d = sp.fraction(sp.together(e))
    n, d = sp.expand(n), sp.expand(d)
    if n == 0 or str(n / d) in seen:
        continue
    seen.add(str(n / d))
    num_s, den_s = sp.latex(n), sp.latex(sp.factor(d)) if R.random() < .5 else sp.latex(d)
    a = sp.apart(n / d, x)
    poly, fr = split(a)
    if not fr:
        continue
    good = m(render(poly, fr))
    ws = [m(render(poly, [(-fr[0][0], fr[0][1])] + fr[1:])), m(render(poly, fr[:-1] + [(sp.expand(fr[-1][0] + 1), fr[-1][1])]))]
    if len(fr) > 1 and fr[0][0] != fr[1][0]:
        ws.append(m(render(poly, [(fr[1][0], fr[0][1]), (fr[0][0], fr[1][1])] + fr[2:])))
    ws.append(m(render(poly, fr[:-1] + [(sp.expand(-fr[-1][0]), fr[-1][1])])))
    if Q(f"تجزئة المقدار $\\dfrac{{{num_s}}}{{{den_s}}}$ إلى كسور جزئية:", good, ws,
         f"المقام $= {sp.latex(sp.factor(d))}$. نكتب كسرًا جزئيًّا لكل عامل ونعوّض أصفار المقام: ${render(poly, fr)}$"):
        c += 1

# find a constant
for _ in range(10):
    r1, r2 = R.sample([-4, -3, -2, -1, 1, 2, 3, 5], 2)
    A, Bc = R.choice([-3, -2, 1, 2, 4]), R.choice([-1, 1, 3, 5])
    n = sp.expand(A * (x - r2) + Bc * (x - r1))
    d = sp.expand((x - r1) * (x - r2))
    which = R.choice(["A", "B"])
    val = A if which == "A" else Bc
    Q(f"إذا كان $\\dfrac{{{sp.latex(n)}}}{{{sp.latex(d)}}} = \\dfrac{{A}}{{{sp.latex(x - r1)}}} + \\dfrac{{B}}{{{sp.latex(x - r2)}}}$ فإن قيمة ${which}$:",
      m(val), [m(v) for v in [-val, A + Bc if which == "A" else A, val + 1, Bc if which == "A" else A + Bc] if v != val],
      f"${sp.latex(n)} = A({sp.latex(x - r2)}) + B({sp.latex(x - r1)})$. بالتعويض بـ $x = {r1 if which == 'A' else r2}$ نجد ${which} = {val}$.")

Q("صورة التجزئة المناسبة للمقدار $\\dfrac{5x + 1}{(x - 3)(x^2 + 4)}$:", "$\\dfrac{A}{x - 3} + \\dfrac{Bx + C}{x^2 + 4}$",
  ["$\\dfrac{A}{x - 3} + \\dfrac{B}{x^2 + 4}$", "$\\dfrac{Ax + B}{x - 3} + \\dfrac{C}{x^2 + 4}$", "$\\dfrac{A}{x - 3} + \\dfrac{B}{x + 2} + \\dfrac{C}{x - 2}$"],
  "العامل التربيعي $x^2 + 4$ لا يمكن تحليله، فبسطه مقدار خطي $Bx + C$.")
Q("صورة التجزئة المناسبة للمقدار $\\dfrac{2x - 7}{x^2 - 9}$:", "$\\dfrac{A}{x - 3} + \\dfrac{B}{x + 3}$",
  ["$\\dfrac{Ax + B}{x^2 - 9}$", "$\\dfrac{A}{x - 9} + \\dfrac{B}{x + 1}$", "$\\dfrac{A}{x - 3} + \\dfrac{Bx + C}{x + 3}$"],
  "$x^2 - 9 = (x - 3)(x + 3)$ عاملان خطيان مختلفان.")
Q("قبل تجزئة $\\dfrac{x^3 + 1}{x^2 - 4}$ يجب:", "قسمة البسط على المقام لأن درجة البسط أكبر من درجة المقام",
  ["تحليل البسط فقط", "لا شيء، نجزّئ مباشرة", "ضرب البسط والمقام في $x$"], "التجزئة المباشرة تتطلب أن تكون درجة البسط أقل من درجة المقام.")
Q("أيّ العوامل التربيعية الآتية لا يمكن تحليله (مميّزه سالب)؟", "$x^2 + x + 3$", ["$x^2 - 4$", "$x^2 + 5x + 6$", "$x^2 - 2x + 1$"],
  "مميّز $x^2 + x + 3$ هو $1 - 12 = -11 < 0$.")
Q("ناتج $\\dfrac{3}{x - 4} - \\dfrac{2}{x + 2}$ في صورة كسر واحد:", "$\\dfrac{x + 14}{(x - 4)(x + 2)}$",
  ["$\\dfrac{x - 2}{(x - 4)(x + 2)}$", "$\\dfrac{1}{(x - 4)(x + 2)}$", "$\\dfrac{5x + 14}{(x - 4)(x + 2)}$"],
  "$\\dfrac{3(x + 2) - 2(x - 4)}{(x - 4)(x + 2)} = \\dfrac{x + 14}{(x - 4)(x + 2)}$", B(39))
Q("إذا كان $R(x) = \\dfrac{2000(4 - 3x)}{(11 - 7x)(7 - 4x)}$ يمثّل الفرق بين اقتران أعلى درجة حرارة للعادم واقتران أقل درجة حرارة، فإن اقتران أعلى درجة حرارة:",
  "$\\dfrac{2000}{7 - 4x}$", ["$\\dfrac{2000}{11 - 7x}$", "$\\dfrac{-2000}{11 - 7x}$", "$\\dfrac{2000}{4 - 3x}$"],
  "بالتجزئة: $R(x) = \\dfrac{2000}{7 - 4x} - \\dfrac{2000}{11 - 7x}$، فالأعلى $\\dfrac{2000}{7 - 4x}$ والأقل $\\dfrac{2000}{11 - 7x}$.", B(47))
