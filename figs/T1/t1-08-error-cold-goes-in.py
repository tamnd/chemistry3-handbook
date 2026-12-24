"""T1, Chapter 8, the wrong ideas. Cold does not flow: one arrow and not two."""

from _t1 import ENERGY, WATER, arrow, page, tint, words
from _t1_08 import METAL, cross, panel, rect

from chb.figlib import FULL, figure

H = 2.3
SKIN = "#C98B5E"


@figure("t1-08-error-cold-goes-in", size=(FULL, H), kind="drawing",
        alt="Two drawings of a hand that touches a cold rail. Left, crossed out: an arrow for cold from the rail into the hand and an arrow for heat from the hand into the rail. Right: one arrow only, for heat, from the hand into the rail.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate(("wrong: two arrows", "the account: one arrow")):
        x = 3.4 + 6.65 * k
        panel(c, x - 3.25, 0.15, x + 3.25, 5.65, name)
        rect(c, x + 1.0, 0.7, x + 1.75, 4.55, fill=tint(METAL, 0.35), width=1.2)
        words(c, x + 2.45, 2.6, ["rail", "5 °C"])
        # a hand from the side: the palm and the fingers that lie on the rail
        c.rounded_rect(x - 2.9, 1.7, x - 1.05, 3.6, 0.35, color="ink", width=1.1, fill=tint(SKIN, 0.45))
        for i in range(4):
            y = 1.78 + 0.46 * i
            c.rounded_rect(x - 1.3, y, x - 0.55, y + 0.4, 0.18, color="ink", width=1.0, fill=tint(SKIN, 0.45))
        words(c, x - 2.0, 2.65, ["hand", "33 °C"])
        if k == 0:
            arrow(c, [(x - 0.5, 3.2), (x + 0.97, 3.2)], "energy", width=1.5)
            arrow(c, [(x + 0.97, 2.1), (x - 0.5, 2.1)], colour=WATER, width=1.8)
            words(c, x + 0.22, 3.6, "heat", colour=ENERGY)
            words(c, x + 0.22, 1.7, "cold", colour=WATER)
            cross(c, x - 0.75, 1.35, x + 1.2, 3.95)
        else:
            arrow(c, [(x - 0.5, 2.65), (x + 0.97, 2.65)], "energy", width=1.7)
            words(c, x + 0.22, 3.1, "heat", colour=ENERGY)
