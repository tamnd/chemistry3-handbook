"""P2, Chapter 7, fig:cat-lab-constant. The data lab, second way: the constant of 1913 from each of the 29 samples, without
and with the products in the pocket."""

import math
import statistics

from _p2_07 import K_FRU, K_GLU, KM, MARK, RED, SUGARS, YEAST, runs

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as pl

DATA = runs(pl.read_table("data/P2/michaelis-menten-1913/extract/time-courses.csv"))
SIGN = {"20.8": (RED, True), "41.6": ("ink", False), "83": (MARK, True), "166.7": (YEAST, False), "333": ("ink", True)}


def constant(a, t, p, q):
    """The law summed over a run: r_max / K_M in 1/min, from p mmol/L split after t minutes."""
    return ((1 / KM - q) * p + (1 + q * a) * math.log(a / (a - p))) / t


def table(q):
    return {n: [(p / float(n), constant(float(n), t, p, q)) for t, p in zip(*DATA[n], strict=True)] for n in SUGARS}


FREE, FULL_LAW = table(0.0), table(1 / K_FRU + 1 / K_GLU)
VALUES = [k for n in SUGARS for _, k in FULL_LAW[n]]
MEAN, SD = statistics.mean(VALUES), statistics.stdev(VALUES)
assert len(VALUES) == 29 and (round(MEAN, 4), round(SD, 4), round(KM * MEAN, 2)) == (0.0455, 0.0034, 0.76)
assert [round(FREE[n][i][1], 3) for n in ("20.8", "83") for i in (0, -1)] == [0.048, 0.032, 0.044, 0.033]
assert [round(FULL_LAW["83"][i][1], 3) for i in (0, -1)] == [0.048, 0.048]
assert round(constant(20.8, 1372, 0.990 * 20.8, 1 / K_FRU + 1 / K_GLU), 4) == 0.0058


@figure("p2-07-lab-constant", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of the constant C in thousandths per minute against the part of the sugar that was split, for five runs. (a) Without "
            "the products: the points fall from about 48 at the left to 32 at the right. (b) With the products: the points "
            "scatter about a level line at 45.5, most of them inside a band of 3.4 on each side.")
def lab_constant(c):
    for x0, rows, words in ((0.0, FREE, "(a) products not counted"), (3.4, FULL_LAW, "(b) products counted")):
        f = pl.Frame(c, (0, 1), (28, 54), box=(x0, 0, x0 + 2.75, 2.3))
        f.axes(r"p/a", r"1000\,C" if x0 == 0 else "", "", "1/min" if x0 == 0 else "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1),
               yticks=(30, 35, 40, 45, 50), over=0.12)
        if rows is FULL_LAW:
            low, high = 1000 * (MEAN - SD), 1000 * (MEAN + SD)
            c.path([f(0, low), f(1, low), f(1, high), f(0, high)], color=None, closed=True, layer=BACK, fill=tint(YEAST, 0.85))
            c.segment(f(0, 1000 * MEAN), f(1, 1000 * MEAN), color=YEAST, width=1.0)
        for n in SUGARS:
            colour, hollow = SIGN[n]
            c.curve([f(p, 1000 * k) for p, k in rows[n]], color=colour, width=0.5)
            for p, k in rows[n]:
                c.point(f(p, 1000 * k), color=colour, hollow=hollow, r=2.1)
        c.text((x0 + 1.4, -0.62), words)
    for i, n in enumerate(SUGARS):
        colour, hollow = SIGN[n]
        c.point((0.75 + 1.05 * i, -0.95), color=colour, hollow=hollow, r=2.1)
        c.text((0.75 + 1.05 * i, -0.95), n + (" mmol/L" if n == "333" else ""), pos="right", gap=5)
