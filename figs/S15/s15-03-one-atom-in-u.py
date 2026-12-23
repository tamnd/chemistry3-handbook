"""S15, Chapter 3, fig:tbl-one-atom-in-u. One atom each of H, C and O on an imagined scale in u."""

from _s15 import page
from _s15_03 import WALL, weigh

from chb.figlib import FULL, elements, figure


@figure("s15-03-one-atom-in-u", size=(FULL, 1.6), kind="drawing",
        alt="Three scales, each with one atom on its pan. The scale with the hydrogen atom shows 1.008 u, the one with the carbon atom 12.01 u, the one with the oxygen atom 16.00 u.")
def f(c):
    page(c, FULL, 1.6)
    for x, s, name in ((2.3, "H", "one atom of H"), (6.73, "C", "one atom of C"), (11.16, "O", "one atom of O")):
        top = weigh(c, x, 0.65, f"{WALL[s]:.3f} u" if s == "H" else f"{WALL[s]:.2f} u", name, w=3.0)
        r = 0.38 if s == "H" else 0.5
        elements.atom(c, (x, top + r), s, r=r)
    c.text((0.1, 3.7), "imagined scales", pos="right", gap=0, color="mutedtext")
