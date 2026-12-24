"""P7, Chapter 14, fig:abs-data-one-cycle. The data lab: seven sums, and the same with the measured first steps."""

from _p7 import STRUT, WATER, page
from _p7_14 import graph, tint

from chb.figlib import BACK, FULL, MARK, figure

ROWS = {"ML": (4.04, 13.75, -11.09), "RPBE + D3": (4.04, 13.75, -11.12), "PBE0": (3.99, 13.64, -11.15), "PBE0 + D3": (3.99, 13.64, -11.21),
        "HSE06": (3.99, 13.63, -11.15), "B3LYP": (4.25, 13.67, -11.02), "measured": (4.21, 13.62, -11.28)}       # eV, Table 1 of jinnouchi2025a
OWN = {k: a / 2 + b + w for k, (a, b, w) in ROWS.items()}
FIRST = ROWS["measured"][0] / 2 + ROWS["measured"][1]
SAME = {k: FIRST + w for k, (_, _, w) in ROWS.items()}
WANT = (4.68, 4.65, 4.485, 4.425, 4.475, 4.775, 4.445), (4.635, 4.605, 4.575, 4.515, 4.575, 4.705, 4.445)
assert all(abs(x - y) < 1e-6 for got, want in zip((OWN, SAME), WANT, strict=True) for x, y in zip(got.values(), want, strict=True))


@figure("p7-14-data-one-cycle", size=(FULL, 2.75), kind="graph",
        alt="Seven rows on a scale from 4.35 to 4.85 volts. Filled marks, own numbers: 4.68, 4.65, 4.49, 4.43, 4.48, 4.78 and 4.45. Open marks, with measured first steps: 4.64, 4.61, 4.58, 4.52, 4.58, 4.71 and 4.45. A band from 4.42 to 4.46.")
def cycle(c):
    page(c, FULL, 2.75)
    f = graph(c, (4.35, 4.85), (0, 7), (2.9, 1.25, 12.9, 5.9), (4.4, 4.5, 4.6, 4.7, 4.8), (), "absolute potential of the hydrogen electrode, V")
    a, b = f(4.42, 0), f(4.46, 7)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(WATER, 0.75), layer=BACK)
    for n, k in enumerate(ROWS):
        y = 6.5 - n
        p, q = f(OWN[k], y), f(SAME[k], y)
        c.text((0.3, p[1]), STRUT + k, pos="right", gap=0)
        if abs(p[0] - q[0]) > 0.3:
            c.segment(p, q, width=0.7)
        c.circle(q, 0.13 if n == 6 else 0.1, color="ink", width=1.0, fill="white", layer=MARK)
        c.circle(p, 0.07 if n == 6 else 0.1, color="accent", fill="accent", layer=MARK)
    c.circle((3.6, 6.5), 0.1, color="accent", fill="accent", layer=MARK)
    c.text((3.75, 6.5), STRUT + "its own numbers", pos="right", gap=2)
    c.circle((7.6, 6.5), 0.1, color="ink", width=1.0, fill="white", layer=MARK)
    c.text((7.75, 6.5), STRUT + "first two steps measured", pos="right", gap=2)
