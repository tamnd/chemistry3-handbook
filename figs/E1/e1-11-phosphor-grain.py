"""E1, Chapter 11, fig:led-phosphor-grain. A cerium guest takes a blue photon and gives a yellow one."""

from _e1 import MINUS, page
from _e1_11 import LIGHT, electron, photon, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-phosphor-grain", size=(FULL, 2.5), kind="mechanism",
        alt="Left: a crystal of yellow balls in rows with one larger ball among them, the guest Ce. A blue wave goes in and a yellow wave comes out. Right: the "
            "same as a ladder. An electron goes up a high step, slides down a little, with a brown arrow for a little warmth, and falls the rest, with yellow light.")
def grain(c):
    page(c, FULL, 2.5)
    s = 0.62
    for i in range(6):
        for j in range(6):
            if (i, j) != (3, 3):
                c.circle((2.0 + s * i, 1.4 + s * j), 0.2, fill=tint("#CA8A04", 0.6), color="#A16207", width=0.5)
    g = (2.0 + 3 * s, 1.4 + 3 * s)
    c.circle(g, 0.31, fill=tint("#7C3AED", 0.55), color="#5B21B6", width=1.1)
    c.text(g, "Ce", size="footnotesize")
    photon(c, (0.35, 4.9), (g[0] - 0.3, g[1] + 0.17), LIGHT["blue"], waves=6)
    photon(c, (g[0] + 0.33, g[1] + 0.05), (6.7, 3.9), LIGHT["yellow"], waves=5)
    words(c, 0.2, 5.45, "blue in", pos="right")
    words(c, 6.15, 4.3, ["yellow", "out"])
    words(c, 3.55, 0.65, "a guest in the crystal")
    x, lo, hi = 9.0, 1.4, 5.0
    mid = lo + 0.804 * (hi - lo)
    for y, a, b in ((lo, x - 0.3, x + 3.2), (hi, x - 0.3, x + 0.9), (mid, x + 1.5, x + 3.2)):
        c.segment((a, y), (b, y), color=MINUS, width=2.0)
    electron(c, (x + 0.2, lo + 0.2), 0.16)
    c.arrow((x + 0.2, lo + 0.42), (x + 0.2, hi - 0.06), color=LIGHT["blue"], width=1.8)
    c.arrow((x + 0.95, hi - 0.03), (x + 1.45, mid + 0.06), color="#B45309", width=1.4)
    c.arrow((x + 2.4, mid - 0.05), (x + 2.4, lo + 0.06), color=LIGHT["yellow"], width=1.8)
    words(c, x + 0.35, 2.75, ["blue", "photon", "in"], pos="right")
    words(c, x + 2.55, 2.75, ["yellow", "photon", "out"], pos="right")
    words(c, x + 1.35, 4.9, "a little warmth", pos="right")
    words(c, x + 1.45, 0.65, "the way of its electron")
