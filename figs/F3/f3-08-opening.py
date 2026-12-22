"""F3, Chapter 8, fig:two-opening. One globe on a balance, two sources of the gas, two masses."""

from _f3_08 import AIR, M_AIR, M_MADE, MADE, globe, tint

from chb.figlib import FULL, figure


def bottle(c, x, colour, words):
    c.path([(x - 0.75, 0), (x + 0.75, 0), (x + 0.75, 2.3), (x + 0.28, 3.0), (x + 0.28, 3.6), (x - 0.28, 3.6), (x - 0.28, 3.0),
            (x - 0.75, 2.3)], closed=True, width=1.0, fill=tint(colour, 0.75))
    c.path([(x, 3.6), (x, 4.15)], width=1.6, color=colour)
    for k, w in enumerate(words):
        c.text((x, -0.55 - 0.62 * k), w, pos="center", color=colour)


@figure("f3-08-opening", size=(FULL, 2.5), kind="apparatus",
        alt="In the middle a glass globe with a tap hangs from one arm of a balance, with weights on the pan of the other arm. On "
            "the left a bottle marked nitrogen from compounds, 2.29947 grams, on the right a bottle marked nitrogen from "
            "air, 2.31011 grams.")
def opening(c):
    c.path([(-0.9, 0), (0.9, 0), (0.5, 0.3), (-0.5, 0.3)], closed=True, width=0.9, fill=tint("muted", 0.8))
    c.segment((0, 0.3), (0, 5.5), width=2.4)
    c.segment((-2.4, 5.5), (2.4, 5.5), width=2.0)
    c.polygon([(-0.2, 5.27), (0.2, 5.27), (0, 5.55)], fill="ink", color="ink", width=0.4)
    c.segment((-2.4, 5.5), (-2.4, 4.4), width=0.7)
    globe(c, -2.4, 2.55, 1.15, tint(AIR, 0.82))
    c.path([(1.6, 1.6), (2.4, 5.5), (3.2, 1.6)], width=0.6)
    c.segment((1.5, 1.6), (3.3, 1.6), width=1.8)
    for x, w, h in ((1.75, 0.42, 0.75), (2.28, 0.36, 0.55), (2.75, 0.26, 0.4)):
        c.path([(x, 1.66), (x + w, 1.66), (x + w, 1.66 + h), (x, 1.66 + h)], closed=True, width=0.6, fill=tint("muted", 0.6))
    bottle(c, -7.0, MADE, ("nitrogen from compounds", f"{M_MADE:.5f} g"))
    bottle(c, 7.0, AIR, ("nitrogen from air", f"{M_AIR:.5f} g"))
    c.text((0, -0.55), "the same globe each time", pos="center")
    for s, colour in ((-1, MADE), (1, AIR)):
        c.arrow((s * 5.8, 3.0), (s * 4.0, 3.0), color=colour, width=1.4)
