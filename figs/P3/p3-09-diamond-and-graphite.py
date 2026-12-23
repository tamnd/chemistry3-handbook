"""P3, Chapter 9, fig:ice-diamond. The potential of diamond minus that of graphite against the pressure at three temperatures."""

import csv

from _p3_09 import ENTROPY, HEAT, STOCK, WORK, dot, draw, graph, page, tint, words

from chb.figlib import FULL, figure

DV = 3.417 - 5.298                         # cm3/mol, which is kJ/(mol GPa)
G = {}
with open("data/P3/sulfur-1995/extract/carbon.csv", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        if _r["phase"] == "diamond":
            G[float(_r["T_K"])] = float(_r["dfG_kJ_per_mol"])


@figure("p3-09-diamond-and-graphite", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Three parallel lines that fall with the pressure. They cross zero at 1.5 gigapascals for 298 kelvin, at 3.1 for 1000 kelvin and at 4.4 for 1500 kelvin. Over zero graphite is lower, under zero diamond is lower.")
def carbon(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 6), (-6, 9), (1.3, 1.15, 11.9, 7.1), (0, 1, 2, 3, 4, 5, 6), (-5, 0, 5), "pressure in GPa", r"$\mu$(diamond) $-$ $\mu$(graphite) \strut in kJ/mol", left=1.15)
    lo, hi = f(0, -6), f(6, 0)
    c.path([(lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1])], closed=True, fill=tint(WORK, 0.88), color=None)
    draw(c, f, [(0, 0), (6, 0)], STOCK, 1.2)
    for T, want, col, dash in ((298.15, 1.5, WORK, "solid"), (1000.0, 3.1, ENTROPY, "dashed"), (1500.0, 4.4, HEAT, "dash dot")):
        g = G[T]
        p0 = -g / DV
        assert round(p0, 1) == want, (T, g, p0)
        draw(c, f, [(0, g), (min(6, (g + 6) / -DV), max(-6, g + DV * 6))], col, 2.4, dash)
        dot(c, f(p0, 0), col, 0.11)
        q = f(p0, 0)
        words(c, q[0] + 0.12, q[1] + 0.25, f"{want} GPa", col, pos="right", size="footnotesize")
        s = f(4.35, g + DV * 4.35) if T < 300 else f(6, g + DV * 6)
        words(c, s[0] + (0.2 if T < 300 else 0.12), s[1] + (0.2 if T < 300 else 0), f"{T:.0f} K", col, pos="right", size="small")
    words(c, *f(4.4, 6.6), "graphite is lower", STOCK)
    words(c, *f(0.25, -4.6), "diamond is lower", WORK, pos="right")
