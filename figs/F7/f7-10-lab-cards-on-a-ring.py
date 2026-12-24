"""F7, Chapter 10, fig:cmb-lab-cards. The eight round cards and the two rings, all in one scale."""

from _f7_10 import DARK, EDGE, FILL, INK, M, page, polar

from chb.figlib import FULL, figure

CM = 0.25                                                                       # one centimetre of the lab in this drawing


def card(c, at, wide, s):
    c.circle(at, wide / 2 * CM, fill=FILL[s], color=EDGE[s], width=1.0)
    c.text(at, "+" if s > 0 else M, color=INK[s])


@figure("f7-10-lab-cards-on-a-ring", size=(FULL, 2.2), kind="drawing",
        alt="Left: two large round cards, 5 centimeters wide, that stand for 2, and six small ones, 3 centimeters wide, that stand for 1. One side has a plus and the other a minus. Middle: a hexagon with the places 1 to 6, each 7 centimeters from the middle. On it lie a large plus, a small plus, a small minus, a large minus, a small minus and a small plus. Right: a square with the places 1 to 4 at the ends of two crossed lines, still empty.")
def cards(c):
    page(c, FULL, 2.2)
    c.text((0.85, 5.2), "one side", size="small")
    c.text((2.65, 5.2), "the other", size="small")
    for y, wide, many in ((4.1, 5, "2 large, for 2"), (1.85, 3, "6 small, for 1")):
        card(c, (0.85, y), wide, 1)
        card(c, (2.65, y), wide, -1)
        r = wide / 2 * CM
        c.text((1.75, y - r - 0.32), many, size="small")
        c.text((1.75, y - r - 0.74), f"{wide} cm wide", size="small")
    at = (6.08, 2.75)
    c.path([polar(7 * CM, 60 * k, at) for k in range(6)], closed=True, color="light", width=1.2)
    c.segment(polar(7 * CM, 0, at), polar(7 * CM, 180, at), color="#94A3B8", width=1.2)
    for k, x in enumerate((2, 1, -1, -2, -1, 1)):
        card(c, polar(7 * CM, 60 * k, at), 5 if abs(x) == 2 else 3, 1 if x > 0 else -1)
        c.text(polar(7 * CM + (0.85 if abs(x) == 2 else 0.58), 60 * k, at), str(k + 1), size="small", color="mutedtext")
    c.text((6.08, 3.0), "14 cm", size="small")
    at = (11.38, 2.75)
    c.path([polar(7 * CM, 90 * k, at) for k in range(4)], closed=True, color="light", width=1.2)
    for k in (0, 1):
        c.segment(polar(7 * CM, 90 * k, at), polar(7 * CM, 90 * k + 180, at), color="#94A3B8", width=1.2)
    for k in range(4):
        c.circle(polar(7 * CM, 90 * k, at), 0.08, fill="white", color=DARK, width=1.0)
        c.text(polar(7 * CM + 0.28, 90 * k, at), str(k + 1), size="small", color="mutedtext")
    c.text((12.15, 3.0), "7 cm", size="small")
