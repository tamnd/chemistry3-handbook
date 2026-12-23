"""O1, Chapter 8, fig:sub-methyl-to-neopentyl. The constants of five bromides with ethoxide at 55 degrees, Dostrovsky and Hughes (1946)."""

import math

import numpy as np
from _o1_08 import CENTRE, IN, OUT, page, table, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = [(r["bromide"], float(r["k2_55c_1e-3_l_per_mol_s"]) * 1e-3, float(r["relative_55c"])) for r in table("rates-1946", "bromides")]
SAY = ("17.6", "1", "0.28", "0.030", r"4.2 \times 10^{-6}")
BRANCH = {"bromomethane": 0, "bromoethane": 0, "1-bromopropane": 1, "1-bromo-2-methylpropane": 2, "1-bromo-2,2-dimethylpropane": 3}
for (_, k, rel), t in zip(ROWS, SAY, strict=True):
    assert abs(k / ROWS[1][1] / rel - 1) < 0.02
assert round(ROWS[0][1] / ROWS[4][1] / 1e6, 1) == 4.2


def skeleton(c, x, y, name):
    """The bromide as a line drawing, with the carbon atom of the bromine at (x, y)."""
    b, u = 0.5, lambda a: np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
    p = np.array([x, y])
    c.segment(p + 0.02 * u(30), p + 0.42 * u(30), color="ink", width=1.1)
    c.label(p + 0.68 * u(30) + [0.02, 0], r"\mathrm{Br}", pos="center", color=OUT)
    if name == "bromomethane":
        c.label(p + [-0.3, -0.05], r"\mathrm{H_3C}", pos="center", box=(0.6, 0.3))
        return
    q = p + b * u(150)
    c.segment(p, q, color="ink", width=1.1)
    for a in {0: (), 1: (210,), 2: (210, 90), 3: (210, 90, 150)}[BRANCH[name]]:
        c.segment(q, q + b * u(a), color="ink", width=1.1)
    c.circle(p, 0.075, fill=CENTRE, color=None)


@figure("o1-08-methyl-to-neopentyl", size=(FULL, 2.75), kind="graph",
        alt="Five points on an axis with powers of ten from 10 to the minus 9 to 1. Bromomethane 0.0344, bromoethane 0.00195, 1-bromopropane 0.000547, "
            "1-bromo-2-methylpropane 0.000058, and 1-bromo-2,2-dimethylpropane 0.00000000826, which is far to the left. Beside them stand the skeletons.")
def methyl_to_neopentyl(c):
    page(c, FULL, 2.75)
    x0, x1 = 6.6, 12.0
    X = lambda k: x0 + (x1 - x0) * (math.log10(k) + 9) / 9
    for n in range(-9, 1):
        c.segment((X(10.0 ** n), 1.15), (X(10.0 ** n), 6.45), color=tint("ink", 0.85), width=0.6)
        if n % 3 == 0:
            c.text((X(10.0 ** n), 0.8), "$10^{%d}$" % n if n else "$1$")
    words(c, (x0 + x1) / 2, 0.25, r"$k_2$ in L/(mol s)", "mutedtext")
    for i, ((name, k, _), t) in enumerate(zip(ROWS, SAY, strict=True)):
        y = 5.9 - 1.05 * i
        skeleton(c, 1.15, y - 0.15, name)
        words(c, 2.1, y, name, "ink", "right")
        c.segment((x0, y), (X(k), y), color=IN, width=1.0)
        c.circle((X(k), y), 0.13, fill=IN, color=None)
        w = 1.75 if "times" in t else 0.17 * len(t) + 0.12
        c.polygon([(X(k) + 0.22, y - 0.24), (X(k) + 0.22 + w, y - 0.24), (X(k) + 0.22 + w, y + 0.24), (X(k) + 0.22, y + 0.24)], fill="white", color=None)
        c.text((X(k) + 0.28, y), "$%s$" % t, pos="right", gap=0)
    words(c, x1 + 0.2, 6.75, "beside the points: bromoethane = 1", "mutedtext", "left")
