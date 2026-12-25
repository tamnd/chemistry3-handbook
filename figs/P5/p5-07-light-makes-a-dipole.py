"""P5, Chapter 7, fig:ram-makes-a-dipole. The cloud of nitrogen in three moments of one swing of the light."""

from _p5 import GREY, STRUT, TURN, atom, page
from _p5_07 import cloud

from chb.figlib import figure


@figure("p5-07-light-makes-a-dipole", size=(5.3, 2.35), kind="drawing",
        alt="Three drawings of a nitrogen molecule that lies flat in its cloud. Left, the pull on the electrons points up, the cloud has moved up, its upper rim has a minus and its lower rim a plus, and a dipole arrow points from minus to plus. Middle, no pull, the cloud sits evenly, no dipole. Right, everything is turned over.")
def makes(c):
    page(c, 5.3, 2.35)
    for x, s, words in ((2.5, 1, "pull up"), (6.73, 0, "no pull"), (10.96, -1, "pull down")):
        y = 3.05
        cloud(c, x, y + 0.24 * s, 1.35, 0.95)
        c.segment((x - 0.5, y), (x + 0.5, y), color=GREY, width=2.4)
        atom(c, x - 0.5, y, "N")
        atom(c, x + 0.5, y, "N")
        if s:
            c.text((x, y + 0.24 * s + 0.68 * s), "$-$")
            c.text((x, y - 0.46 * s), "$+$")
            c.arrow((x - 1.75, y - 0.65 * s), (x - 1.75, y + 0.65 * s), color=TURN, width=1.8)
            c.arrow((x + 1.65, y + 0.5 * s), (x + 1.65, y - 0.5 * s), width=1.4)
            c.text((x + 1.75, y), r"$\mu$", pos="right", gap=0)
        else:
            c.text((x, y - 1.25), r"$\mu = 0$")
        c.text((x, 5.3), STRUT + words)
    c.text((1.1, 1.65), STRUT + "pull on", size="small", color=TURN)
    c.text((1.1, 1.27), STRUT + "the electrons", size="small", color=TURN)
    c.arrow((2.5, 0.55), (10.96, 0.55), width=0.8)
    c.text((6.73, 0.5), STRUT + "half a swing of the light", pos="below", size="small", gap=0)
