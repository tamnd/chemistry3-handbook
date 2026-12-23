"""P3, Chapter 2, fig:acc-gas-law. At 3 bar the gas law allows many pairs of T and V; the account of the energy picks one."""

import numpy as np
from _p3 import STOCK, STRUT, page
from _p3_02 import COOL, HOT
from _p3_ideas import box, link

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 2.6
A, B = (293, 1 / 3), (401, 401 / 293 / 3)
assert round(B[1], 3) == 0.456


@figure("p3-02-misconception-gas-law-warms", size=(W, H), kind="map",
        alt="Left: at 3 bar the volume, as a part of the first volume, is a straight line against the temperature. Two points on it are marked: 293 kelvin with 0.333 and 401 kelvin with 0.456. Right: the question whether heat gets out. Yes "
            "leads to 293 kelvin, no leads to 401 kelvin.")
def gas_law(c):
    page(c, W, H)
    f = ph.Frame(c, (270, 430), (0.25, 0.52), box=(1.35, 1.0, 6.4, 5.4))
    for v in (0.3, 0.4, 0.5):
        c.segment(f(270, v), f(430, v), color="light", width=0.5, layer=0)
        c.text((1.2, f(270, v)[1]), STRUT + f"{v:.1f}", pos="left", gap=0)
    for t in (300, 350, 400):
        c.segment(f(t, 0.25), (f(t, 0)[0], f(t, 0.25)[1] - 0.08), color="ink", width=0.8)
        c.text((f(t, 0)[0], 0.68), STRUT + str(t))
    c.arrow(f(270, 0.25), (6.75, 1.0), color="ink", width=1.0)
    c.arrow(f(270, 0.25), (1.35, 5.75), color="ink", width=1.0)
    c.text((6.3, 0.35), "$T$ (K)")
    c.text((1.5, 6.05), "$V/V_1$ at 3 bar", pos="right", gap=0)
    c.path([f(t, t / 293 / 3) for t in np.linspace(274, 425, 5)], color=STOCK, width=1.6)
    for (t, v), colour, words, side in ((A, COOL, "293 K, 0.333", "below right"), (B, HOT, "401 K, 0.456", "above left")):
        c.circle(f(t, v), 0.12, color=colour, width=1.0, fill=colour, n=22)
        c.text(f(t, v), STRUT + words, pos=side, gap=5, color=colour)
    c.text((3.0, 3.95), STRUT + "the gas law:", color=STOCK)
    c.text((3.0, 3.5), STRUT + "all points", color=STOCK)
    q = box(c, 10.2, 4.7, 4.6, 1.15, ["the account of the energy:", "does heat get out?"], STOCK, strong=True)
    yes = box(c, 8.85, 1.7, 2.35, 1.15, ["in a bath,", "slowly: 293 K"], COOL)
    no = box(c, 11.75, 1.7, 2.35, 1.15, ["wrapped,", "fast: 401 K"], HOT)
    link(c, q, yes, STRUT + "yes", side=-1)
    link(c, q, no, STRUT + "no", side=1)
