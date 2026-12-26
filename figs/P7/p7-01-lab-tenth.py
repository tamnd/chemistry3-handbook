"""P7, Chapter 1, fig:mob-lab-tenth. Nine parts of water for a weak and for a strong acid."""

import math

from _p7 import STRUT, page, tint
from _p7_01 import names
from _p7_numbers import MOLAR

from chb.figlib import figure
from chb.figlib import physics as ph

KA = 1.74e-5


def weak(c):
    """The conductivity in S/m of ethanoic acid with c mol/L, from the limiting values."""
    h = (-KA + math.sqrt(KA * KA + 4 * KA * c)) / 2
    return 1000 * h * (MOLAR["H+"] + MOLAR["Ac-"]) * 1e-4


def strong(c):
    return 1000 * c * (MOLAR["H+"] + MOLAR["Cl-"]) * 1e-4


PAIRS = (("vinegar", weak(0.83), weak(0.083)), ("hydrochloric acid", strong(0.01), strong(0.001)))
assert round(PAIRS[0][1], 3) == 0.148 and round(PAIRS[0][2], 4) in (0.0465, 0.0466)
assert round(PAIRS[0][2] / PAIRS[0][1], 2) == 0.31 and abs(PAIRS[1][2] / PAIRS[1][1] - 0.1) < 1e-9


@figure("p7-01-lab-tenth", size=(5.05, 2.4), kind="graph",
        alt="Two pairs of bars for the conductivity in siemens per metre. Vinegar has 0.148 before and 0.047 after nine parts of "
            "water, which is 0.31 of it. Hydrochloric acid with 0.01 moles in a litre has 0.426 before and 0.043 after, a tenth.")
def tenth(c):
    page(c, 5.05, 2.4)
    f = ph.Frame(c, (0, 2), (0, 0.45), box=(1.3, 0.95, 9.6, 5.2))
    f.axes("", "", "", "", xticks=(), yticks=(0, 0.1, 0.2, 0.3, 0.4), over=0.15)
    names(c, f, "", "conductivity in S/m", up=0.2)
    for j, (name, a, b) in enumerate(PAIRS):
        for dx, v, k in ((0.2, a, 0.5), (0.5, b, 0.85)):
            p, q = f(j + dx, 0), f(j + dx + 0.26, v)
            c.path([(p[0], p[1]), (q[0], p[1]), (q[0], q[1]), (p[0], q[1])], closed=True, color="accent", width=0.9, fill=tint("accent", k))
            c.text(((p[0] + q[0]) / 2, q[1]), STRUT + (f"{v:.3f}"), pos="above", gap=0)
        c.text(f(j + 0.48, 0) + (0, -0.1), STRUT + name, pos="below", gap=1)
        c.text(f(j + 0.63, b) + (0, 0.75), STRUT + rf"$\times\,{b / a:.2f}$")
    for y, k, words in ((3.9, 0.5, "before"), (3.2, 0.85, "after")):
        c.path([(10.2, y - 0.15), (10.55, y - 0.15), (10.55, y + 0.15), (10.2, y + 0.15)], closed=True, color="accent", width=0.9, fill=tint("accent", k))
        c.text((10.7, y), STRUT + words, pos="right", gap=0)
