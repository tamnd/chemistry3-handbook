"""P3, Chapter 12, fig:ext-how-a-program-does-it. A walk in steps to the lowest point of the map."""

from _p3_12 import A0, B0, BAD, dot, height, land, page, ph, words

from chb.figlib import FULL, figure

COLOURS = "real"
LEVELS = (-21.97, -21.85, -21.5, -21)


def lowest(fn, lo, hi):
    """The place of the lowest value of a curve with one valley (golden section)."""
    g = (5 ** 0.5 - 1) / 2
    for _ in range(90):
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, b) if fn(a) < fn(b) else (a, hi)
    return (lo + hi) / 2


def walk(steps):
    a, b, way = 0.0, 0.0, [(0.0, 0.0)]
    for k in range(steps):
        if k % 2 == 0:
            a = lowest(lambda v: height(v, b), b + 1e-9, 1 - b - 1e-9)
        else:
            b = lowest(lambda v: height(a, v), 1e-9, min(a, 1 - a) - 1e-9)
        way.append((a, b))
    return way


WAY = walk(9)
assert [(round(a, 3), round(b, 3)) for a, b in WAY[1:5]] == [(0.846, 0.0), (0.846, 0.083), (0.782, 0.083), (0.782, 0.113)]
assert all(height(*q) <= height(*p) + 1e-9 for p, q in zip(WAY, WAY[1:], strict=False))


@figure("p3-12-how-a-program-does-it", size=(FULL, 3.2), kind="graph",
        alt="A part of the map of steam on carbon around the lowest point, with lines of equal height. A zigzag comes in from the left along the "
            "lower border to 0.85, goes up to 0.08, left to 0.78, up to 0.11 and so on, with shorter and shorter steps, to the lowest point.")
def program(c):
    page(c, FULL, 3.2)
    x0, x1, y1 = 0.6, 0.95, 0.24
    f = ph.Frame(c, (x0, x1), (0, y1), box=(1.4, 1.0, 10.6, 7.0))
    f.axes("\\xi_1", "\\xi_2", "mol", "mol", xticks=(0.6, 0.7, 0.8, 0.9), yticks=(0, 0.05, 0.1, 0.15, 0.2), grid=False)
    land(c, f, LEVELS, window=(x0, x1, 0, y1))
    way = [(x0, 0.0), *WAY[1:]]
    c.path([f(*p) for p in way], color=BAD, width=1.6)
    c.arrow(f(x0, 0), f(0.7, 0), color=BAD, width=1.6)
    for k, p in enumerate(WAY[1:5]):
        dot(c, f(*p), BAD, r=0.08)
        words(c, f(*p), str(k + 1), pos=("above right", "right", "left", "above left")[k], color=BAD, gap=5)
    dot(c, f(A0, B0), r=0.11)
    words(c, f(0.87, 0.205), "lowest point", pos="right", gap=2)
    c.segment(f(0.868, 0.203), f(A0 + 0.005, B0 + 0.004), color="muted", width=0.8)
    words(c, f(0.655, 0.0), "from pure steam", pos="above", color=BAD, gap=5)
