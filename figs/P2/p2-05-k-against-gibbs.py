"""P2, Chapter 5, fig:far-k-against-gibbs. log K against the Gibbs energy of reaction at 25 °C: a straight line."""

import math

from _p2_05 import ACID, IODIDE, RT, SHIFT, SPLIT, VAPOUR, constant, of

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

STEP = RT * math.log(10)
DOTS = ((SHIFT, r"\mathrm{CO + H_2O}", "above right"), (IODIDE, r"\mathrm{H_2 + I_2}", "above right"),
        (SPLIT, r"\mathrm{N_2O_4}", "right"), (VAPOUR, "water dries", "below left"), (ACID, "vinegar acid", "below left"))
assert all(abs(math.log10(constant(t)) + of("dfG", t) / STEP) < 1e-9 for t, _n, _p in DOTS)


@figure("p2-05-k-against-gibbs", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="The logarithm of K, with K from 10 to the minus 6 to 10 to the 6, against the Gibbs energy of reaction from minus 35 "
            "to 35 kilojoules per mole. A straight line falls through K = 1 at zero. Five reactions lie on it. A small stair shows "
            "that 5.7 kilojoules per mole more divide K by ten.")
def k_against_gibbs(c):
    pl.plot_frame(c, -35, 35, -6, 6, x=r"\Delta G^\circ", y="", xunit="kJ/mol", xticks=(-30, -20, -10, 10, 20, 30), yticks=())
    for e in range(-6, 7, 2):
        c.tick((-35, e), (1, 0), 4)
        c.label((-35, e), f"10^{{{e}}}" if e else "1", pos="left", gap=5)
    c.label((-35, 6), "K", pos="above left", gap=5)
    c.segment((-35, 0), (35, 0), color="muted", width=0.6)
    c.segment((0, -6), (0, 6), color="muted", width=0.6)
    c.segment((-6 * STEP, 6), (6 * STEP, -6), color="accent", width=1.6)
    for terms, name, pos in DOTS:
        p = (of("dfG", terms), math.log10(constant(terms)))
        c.point(p, r=2.5)
        (c.text if " " in name and "mathrm" not in name else c.label)(p, name, pos=pos, gap=3)
    x, y = 2 * STEP, -2
    c.path([(x, y), (x + STEP, y), (x + STEP, y - 1)], color="#C2681C", width=1.1)
    c.text((x + STEP / 2, y), "5.7", pos="above", gap=2, color="#C2681C")
    c.text((x + STEP, y - 0.5), "ten times", pos="right", gap=3, color="#C2681C")
