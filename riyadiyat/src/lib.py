import random, subprocess, os, json
from fractions import Fraction as F

BOOK = "/root/.claude/uploads/4b3acdef-a6f2-55e5-8c25-1dca67660b71/7082e3d5-_______.pdf"
WB = "/root/.claude/uploads/4b3acdef-a6f2-55e5-8c25-1dca67660b71/e8617ce7-______________1.pdf"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QS = []
CUR = {"u": 1, "l": 1}
R = random.Random(2026)


def lesson(u, l):
    CUR["u"], CUR["l"] = u, l
    R.seed(u * 100 + l)


def fs(x):
    """format number (int/Fraction/float) as latex."""
    if isinstance(x, float) and x.is_integer():
        x = int(x)
    if isinstance(x, F):
        if x.denominator == 1:
            return str(x.numerator)
        sg = "-" if x < 0 else ""
        return f"{sg}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}"
    return str(x)


def m(s):
    return f"${s}$"


def Q(q, correct, wrongs, s="", src="توليد", img=None):
    correct = str(correct)
    opts = [correct]
    for w in wrongs:
        w = str(w)
        if w not in opts:
            opts.append(w)
        if len(opts) == 4:
            break
    if len(opts) < 4:
        assert src == "توليد", (q, opts)
        return False
    R.shuffle(opts)
    d = {"u": CUR["u"], "l": CUR["l"], "src": src, "q": q, "o": opts, "a": opts.index(correct), "s": s}
    if img:
        d["img"] = img
    QS.append(d)
    return True


def crop(pdf, page, x, y, w, h, name):
    """coords in 100dpi page units (as seen in Read images ~827x1103)."""
    out = os.path.join(ROOT, "img", name)
    if not os.path.exists(out + ".png"):
        r = 150
        k = r / 100
        subprocess.run(["pdftoppm", "-png", "-r", str(r), "-f", str(page), "-l", str(page), "-singlefile",
                        "-x", str(int(x * k)), "-y", str(int(y * k)), "-W", str(int(w * k)), "-H", str(int(h * k)),
                        pdf, out], check=True, stderr=subprocess.DEVNULL)
    return "img/" + name + ".png"


def bimg(page, x1, y1, x2, y2, name):
    return crop(BOOK, page, x1, y1, x2 - x1, y2 - y1, name)


def wimg(page, x1, y1, x2, y2, name):
    return crop(WB, page, x1, y1, x2 - x1, y2 - y1, name)


def near(v, n=3, spread=None):
    """numeric distractors around v."""
    out = []
    cands = [v + 1, v - 1, -v, v + 2, v - 2, 2 * v, v + 3, v * 3]
    R.shuffle(cands)
    for c in cands:
        if c != v and c not in out:
            out.append(c)
    return out


def lin(a, b, var="x"):
    """latex for a*x+b with ints/fractions."""
    a, b = F(a), F(b)
    s = ""
    if a == 1:
        s = var
    elif a == -1:
        s = "-" + var
    elif a != 0:
        s = fs(a) + var
    if b != 0:
        if s:
            s += (" + " if b > 0 else " - ") + fs(abs(b))
        else:
            s = fs(b)
    return s or "0"
