"""S13, Chapter 9, fig:mos-mass-goes-up-but. The masses of the elements 1 to 60 against their place, with the three steps down."""

from _s13_09 import MASS, RED, SYMBOL, TEAL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PAIRS = ((18, "Ar, K", (9.0, 63)), (27, "Co, Ni", (19.0, 88)), (52, "Te, I", (43.5, 148)))


@figure("s13-09-mass-goes-up-but", size=(FULL, 3.0), kind="graph", aspect="auto",
        alt="A graph of the mass against the place from 1 to 60. The points go up from 1 to 144. Three pairs of points are red and have a ring: argon and potassium, cobalt and nickel, tellurium and iodine. In each pair the second point is a little lower.")
def graph(c):
    ph.plot_frame(c, 0, 61, 0, 155, r"\text{place}", r"\text{mass}", "", "u", xticks=range(0, 61, 10), yticks=range(0, 151, 25))
    for z, _, _ in PAIRS:
        c.point((z + 0.5, (MASS[SYMBOL[z]] + MASS[SYMBOL[z + 1]]) / 2), r=6.5, color=RED, hollow=True)
    odd = {z + k for z, _, _ in PAIRS for k in (0, 1)}
    for z in range(1, 61):
        if SYMBOL[z] in MASS:
            c.point((z, MASS[SYMBOL[z]]), r=2.0 if z in odd else 1.5, color=RED if z in odd else TEAL)
    c.text((43, 80), "no mass at 43", pos="below", color="mutedtext")
    c.segment((43, 81), (43, 95), color="muted", width=0.6)
    for z, name, to in PAIRS:
        y = (MASS[SYMBOL[z]] + MASS[SYMBOL[z + 1]]) / 2
        c.segment((z - 0.35, y + 4.5), (to[0] + 1.0, to[1] - 1.5), color=RED, width=0.6)
        c.text(to, name, pos="above", color=RED, gap=1)
