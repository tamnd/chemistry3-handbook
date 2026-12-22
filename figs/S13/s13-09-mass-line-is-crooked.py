"""S13, Chapter 9, fig:mos-mass-line-is-crooked. The same roots against the mass: the path goes back from cobalt to nickel."""

from _s13_09 import AMBER, MASS, RED, STRONG, SYMBOL, TEN, root

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s13-09-mass-line-is-crooked", size=(FULL, 3.2), kind="graph", aspect="auto",
        alt="A graph of the root of the frequency against the mass from 38 to 68. The ten points, joined by a path, do not lie on a straight line. From cobalt at 58.93 to nickel at 58.69 the path goes back to the left while it goes up.")
def path(c):
    ph.plot_frame(c, 38, 68, 0.85, 1.5, r"\text{mass}", r"\sqrt{f}", "u", "", xticks=range(40, 66, 5), yticks=(0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5))
    pts = {z: (MASS[SYMBOL[z]], root(STRONG[z])) for z in TEN}
    c.path([pts[z] for z in TEN], color="muted", width=1.0)
    c.path([pts[27], pts[28]], color=RED, width=2.0)
    for z in TEN:
        hot = z in (27, 28)
        c.point(pts[z], color=RED if hot else AMBER, r=2.6 if hot else 2.2)
        c.label(pts[z], rf"\mathrm{{{SYMBOL[z]}}}", pos="below right" if z in (27, 29, 30, 26) else "above left", size="small", gap=3)
    c.text((55.5, 1.42), "back by 0.24", pos="left", color=RED)
    c.segment((55.6, 1.42), (58.6, 1.325), color=RED, width=0.6)
