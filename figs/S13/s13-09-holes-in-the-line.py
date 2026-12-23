"""S13, Chapter 9, fig:mos-holes-in-the-line. The lines of the second shell, places 40 to 79, with the three places that Moseley
named as empty in 1914. The path between the points is drawn from point to point."""

from _s13_09 import GREY, HEAVY, RED, TEAL, root

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NAMED = (43, 61, 75)
SHOWN = {42: "Mo", 47: "Ag", 60: "Nd", 74: "W", 79: "Au"}


def between(z):
    a, b = max(k for k in HEAVY if k < z), min(k for k in HEAVY if k > z)
    return root(HEAVY[a]) + (root(HEAVY[b]) - root(HEAVY[a])) * (z - a) / (b - a)


@figure("s13-09-holes-in-the-line", size=(FULL, 3.3), kind="graph", aspect="auto",
        alt="A graph of the root of the frequency against the proton number from 39 to 80. The points of 24 elements lie on one nearly straight line from zirconium, 40, to gold, 79. Twelve places have a short grey stroke. Three places have an open red ring with a number: 43, 61 and 75. Place 72 has a red stroke with its number.")
def line(c):
    ph.plot_frame(c, 39, 80, 0.6, 1.6, "Z", r"\sqrt{f}", xticks=range(40, 81, 5), yticks=(0.6, 0.8, 1.0, 1.2, 1.4, 1.6))
    c.path([(z, root(HEAVY[z])) for z in sorted(HEAVY)], color=TEAL, width=0.9)
    for z in range(40, 80):
        if z in HEAVY:
            c.point((z, root(HEAVY[z])), color=TEAL, r=2.0)
        elif z in NAMED:
            c.point((z, between(z)), color=RED, r=3.4, hollow=True)
            c.label((z, between(z)), str(z), pos="below right", color=RED, gap=5)
        else:
            c.segment((z, between(z) - 0.025), (z, between(z) + 0.025), color=RED if z == 72 else GREY, width=1.6)
    c.label((72, between(72) - 0.025), "72", pos="below right", color=RED, gap=3)
    for z, name in SHOWN.items():
        c.label((z, root(HEAVY[z])), rf"\mathrm{{{name}}}", pos="above", size="small", gap=8)
