"""E1, Chapter 1, fig:soa-why-not-at-home. What lye does to skin, to eyes and in water, and a door with a lock."""

from _e1 import page
from _e1_01 import SKIN, STRUT, WATER, bead, ellipse, hand, tint
from _e1_ghs import pictogram

from chb.figlib import FILL, FULL, figure

COLOURS = "real"
RED = "#BE123C"


@figure("e1-01-why-not-at-home", size=(FULL, 2.0), kind="drawing",
        alt="The hazard pictogram for corrosive, and beside it four small pictures: a hand with a burn, with the words it burns skin; an eye, with the "
            "words it can blind; a drop of water with heat over it, with the words it heats water; and a closed cupboard with a lock.")
def why_not_at_home(c):
    page(c, FULL, 2.0)
    pictogram(c, 1.45, 2.85, 1.3, "GHS05")
    c.text((1.45, 1.05), STRUT + "lye: corrosive")
    xs = (4.3, 6.95, 9.6, 12.1)
    hand(c, (xs[0], 1.95), 0.95)
    c.path(ellipse((xs[0] + 0.05, 2.5), 0.25, 0.2), closed=True, color=RED, width=0.7, fill=tint(RED, 0.35))
    p = (xs[1], 2.85)
    c.path(ellipse((p[0], p[1] - 0.55), 1.15, 1.15, a0=28.6, a1=151.4)[::-1] + ellipse((p[0], p[1] + 0.55), 1.15, 1.15, a0=208.6, a1=331.4)[::-1], closed=True,
           color="ink", width=1.1, fill="white", layer=FILL)
    c.circle(p, 0.42, color="ink", width=0.8, fill="#7C9CB0")
    c.circle(p, 0.19, color=None, fill="ink")
    c.path([(p[0] - 1.0, p[1] + 0.75), (p[0] - 0.4, p[1] + 1.0), (p[0] + 0.4, p[1] + 1.0), (p[0] + 1.0, p[1] + 0.75)], color=SKIN, width=2.0)
    bead(c, (xs[2], 2.5), 0.55)
    for dx in (-0.35, 0, 0.35):
        c.path([(xs[2] + dx + 0.07 * (-1) ** j, 3.25 + 0.17 * j) for j in range(6)], color=RED, width=1.1)
    x = xs[3]
    c.rounded_rect(x - 0.85, 1.9, x + 0.85, 4.1, 0.06, color="ink", width=1.1, fill="#E7D8C3")
    c.segment((x, 1.9), (x, 4.1), color="ink", width=0.8)
    c.path(ellipse((x, 3.05), 0.2, 0.26, a0=0, a1=180), color="ink", width=1.8)
    c.rounded_rect(x - 0.3, 2.55, x + 0.3, 3.05, 0.05, color="ink", width=0.8, fill="#FCD34D")
    for q, words in zip(xs, ("it burns skin", "it can blind", "it heats water", "locked away"), strict=True):
        c.text((q, 1.05), STRUT + words)
    c.text((6.73, 0.4), STRUT + "Factories work with it. A kitchen is no place for it.", color="mutedtext")
