"""S13, Chapter 10, fig:tre-order-the-circles. Three atoms and three places from large to small: the still picture."""

from _s13 import page, tile
from _s13_10 import ALONG, RADIUS

from chb.figlib import WIDE, figure

NAMES = ("Cl", "K", "Na")
assert sorted(NAMES, key=RADIUS.get, reverse=True) == ["K", "Na", "Cl"]


@figure("s13-10-order-the-circles", size=(WIDE, 1.7), kind="drawing",
        alt="Three cards, chlorine, potassium and sodium, over three empty places. The places are marked largest, middle and smallest.")
def order(c):
    page(c, WIDE, 1.7)
    for i, s in enumerate(NAMES):
        tile(c, 2.35 + 2.4 * i, 2.75, s, None, w=1.2, h=1.25)
    for i, w in enumerate(("largest", "middle", "smallest")):
        x = 2.95 + 2.4 * i
        c.rounded_rect(x - 0.6, 0.85, x + 0.6, 2.1, 0.06, color=ALONG, width=0.9, dash="dashed")
        c.text((x, 1.47), "?", color=ALONG)
        c.text((x, 0.4), w, pos="center", size="footnotesize")
