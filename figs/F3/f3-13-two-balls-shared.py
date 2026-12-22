"""F3, Chapter 13, fig:con-two-balls-shared. The squares of two balls and of their mean, separate and shared."""

import math

from _f3_13 import DOUBT, READ, rows, tint

from chb.figlib import FULL, figure

PART = {r["part"]: (float(r["Si28kg01a_PTB_ppb"]), float(r["Si28kg01b_PTB_ppb"])) for r in rows("data/F3/bartl-2017/extract/budget.csv")}
SHARED = sum(PART[k][0] ** 2 for k in ("lattice parameter", "sphere volume", "sphere mass"))
OWN = [sum(PART[k][i] ** 2 for k in ("molar mass", "surface", "point defects")) for i in (0, 1)]
MEAN = sum(OWN) / 4 + SHARED
assert (round(OWN[0]), round(OWN[1]), round(SHARED), round(MEAN), f"{math.sqrt(MEAN):.1f}") == (82, 76, 113, 153, "12.4")
assert f"{math.sqrt(SHARED):.1f}" == "10.6" and [f"{math.sqrt(o + SHARED):.1f}" for o in OWN] == ["14.0", "13.8"]


@figure("f3-13-two-balls-shared", size=(FULL, 2.3), kind="graph",
        alt="Four columns of squares of uncertainties. The first ball has 113 shared and 82 of its own. The second has 113 shared and 76 of "
            "its own. Their mean has 113 shared and 40 of its own. The mean of very many balls has 113 shared and nothing else.")
def two_balls_shared(c):
    s = 3.9 / 200
    columns = (("first ball", OWN[0]), ("second ball", OWN[1]), ("mean of two", sum(OWN) / 4), ("mean of very many", 0))
    for k, (name, own) in enumerate(columns):
        x = 1.1 + 2.9 * k
        c.polygon([(x, 0), (x + 1.5, 0), (x + 1.5, s * SHARED), (x, s * SHARED)], fill=tint(DOUBT, 0.4), color=DOUBT, width=0.9)
        c.text((x + 0.75, s * SHARED / 2), f"{SHARED:.0f}", pos="center")
        if own:
            c.polygon([(x, s * SHARED), (x + 1.5, s * SHARED), (x + 1.5, s * (SHARED + own)), (x, s * (SHARED + own))], fill=tint(READ, 0.45), color=READ, width=0.9)
            c.text((x + 0.75, s * (SHARED + own / 2)), f"{own:.0f}", pos="center")
        c.text((x + 0.75, s * (SHARED + own) + 0.3), f"u = {math.sqrt(SHARED + own):.1f}", pos="center")
        c.text((x + 0.75, -0.35), name, pos="center")
    c.segment((0.6, 0), (12.4, 0), width=0.8)
    c.path([(0.6, s * SHARED), (12.4, s * SHARED)], color=DOUBT, width=0.6, dash="dashed")
    c.text((12.35, s * SHARED + 0.62), "own", pos="center", color=READ)
    c.text((12.35, s * SHARED - 0.62), "shared", pos="center", color=DOUBT)
