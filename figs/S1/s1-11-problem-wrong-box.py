"""S1, Chapter 11, fig:new-problem-wrong-box. Three boxes with three things each. The can is in the box for paper."""

from _s1 import CM, Art, ground, page
from _s1_11 import front, old

from chb.figlib import FULL, figure

COLOURS = "real"
IN = {"paper": (("news", -0.9, 0.86, 5), ("steel", 0.0, 0.82, 0), ("tube", 1.05, 1.0, -8)), "glass": (("glass jar", -1.1, 0.95, 0), ("glass bottle", 0.0, 1.0, 0), ("glass", 1.1, 1.15, 0)),
      "metal": (("aluminium", -1.1, 0.82, -5), ("steel", 0.0, 0.82, 0), ("aluminium", 1.1, 0.82, 6))}


@figure("s1-11-problem-wrong-box", size=(FULL, 2.4), kind="drawing",
        alt="Three boxes with three things each. The box with the sign for paper has a newspaper, a metal can and a tube of card. The box for glass has a jar, a bottle and a drinking glass. "
            "The box for metal has three cans.")
def wrong_box(c):
    page(c, FULL, 2.4)
    ground(c, 0.05, 0.05, 13.4, CM * 2.4 - 0.05)
    for k, (kind, things) in enumerate(IN.items()):
        x = 2.3 + 4.43 * k
        for name, dx, s, t in things:
            old(Art(c, (x + dx, 2.55), s, turn=t), name)
        front(Art(c, (x, 0.95)), kind, w=1.85, h=2.15)
        Art(c).word((x, 0.45), kind)
