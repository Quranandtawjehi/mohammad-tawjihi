from lib import *
import sympy as sp

x, t, h = sp.symbols("x t h")
DNE = "غير موجودة"


def L(v):
    return sp.latex(sp.nsimplify(v) if isinstance(v, (int, float)) else v)


def numw(v):
    v = sp.sympify(v)
    out = []
    for w in [v + 1, -v, 2 * v, v - 1, v / 2, v + 2, 0, 1, -1]:
        w = sp.simplify(w)
        if w != v and w not in out:
            out.append(w)
    return out


def LQ(q, v, s="", src="توليد", img=None, extra=(), dne=True):
    """v = sympy value or DNE."""
    if v == DNE:
        c = DNE
        ws = list(extra) + ["$0$", "$1$", "$-1$", "$2$"]
    else:
        c = m(L(v))
        ws = list(extra) + [m(L(w)) for w in numw(v)]
        if dne:
            ws.insert(len(extra) + 1, DNE)
    return Q(q, c, ws, s, src, img)


def lim(expr, a, d=""):
    return f"\\lim\\limits_{{x \\to {a}{d}}} {expr}"


def terms(f, v=x):
    out = []
    for tm in sp.Add.make_args(sp.expand(f)):
        c, n = tm.as_coeff_exponent(v)
        out.append((c, n))
    return out


def dwrong(f, v=x):
    T = terms(f, v)
    w1 = sum(c * n * v ** n if n != 0 else c for c, n in T)
    w2 = sum(c * v ** (n - 1) for c, n in T if n != 0)
    w3 = sum(c * (n - 1) * v ** (n - 1) for c, n in T if n != 0)
    w4 = sum(c * n * v ** (n + 1) for c, n in T if n != 0)
    return [w1, w2, w3, w4]


def DQ(q, f, s="", src="توليد", img=None, v=x, extra=()):
    d = sp.diff(f, v)
    ws = list(extra) + [m(sp.latex(w)) for w in dwrong(f, v) if sp.simplify(w - d) != 0] + [m(sp.latex(d + 1)), m(sp.latex(-d)), m(sp.latex(2 * d))]
    return Q(q, m(sp.latex(d)), ws, s or f"$\\frac{{d}}{{d{v}}}\\left({sp.latex(f)}\\right) = {sp.latex(d)}$", src, img)


def line(mm, x0, y0):
    return sp.expand(mm * (x - x0) + y0)


def yeq(e):
    return f"$y = {sp.latex(e)}$"
