"""S13, Chapter 11, fig:fam-boiling-of-noble-gases. The boiling points of the six noble gases."""

from _s13 import page
from _s13_11 import GAS, NOBLE, card

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

VALUES = [card(s).boiling for s in NOBLE]
assert [f"{v:.0f}" for v in VALUES] == ["-269", "-246", "-186", "-153", "-108", "-62"]


@figure("s13-11-boiling-of-noble-gases", size=(WIDE, 2.9), panels=1, kind="graph",
        alt="Six points that climb from left to right. The boiling points are minus 269 degrees Celsius for helium, minus 246 for neon, minus 186 for argon, minus 153 for "
            "krypton, minus 108 for xenon and minus 62 for radon. A dashed line at minus 273 is the lowest temperature that there is.")
def boiling(c):
    page(c, WIDE, 2.9)
    f = ph.Frame(c, (0, 6.6), (-290, -40), box=(1.5, 0.9, 9.6, 6.5))
    f.axes("", r"\text{boiling point}", "", r"\mathrm{^\circ C}", xticks=range(1, 7), xticklabels=[rf"\mathrm{{{s}}}" for s in NOBLE], yticks=range(-250, -49, 50))
    c.path([f(0, -273), f(6.6, -273)], color="mutedtext", width=1.0, dash="dashed")
    c.text(f(6.5, -273), "nothing is colder", pos="above left", gap=2, size="footnotesize", color="mutedtext")
    f.curve((range(1, 7), VALUES), color=GAS, width=0.8, dash="dotted")
    for k, v in enumerate(VALUES, 1):
        c.point(f(k, v), color=GAS, r=2.6)
        c.label(f(k, v), f"{v:.0f}", pos="above left", size="footnotesize", gap=3, tick=True)
