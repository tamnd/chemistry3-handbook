"""F2, Chapter 6, fig:bat-cups-table. The things on the table for lab:bat-two-cups, from the side: the bowl with ice and water, the cup in it, the thermometer."""

import math

from _f2_06 import COLD, HOT, STEEL, tint

from chb.figlib import FULL, figure

WARM_WATER = "#E0A030"
BOTTOM, TOP, HIGH, LEVEL = 2.9, 3.3, 8.4, 5.2                  # cm: a steel cup, and how high the water stands in it


def half(h):
    return BOTTOM + (TOP - BOTTOM) * h / HIGH                  # half the width of the cup at the height h


def volume(h):
    return math.pi * h * (BOTTOM ** 2 + BOTTOM * half(h) + half(h) ** 2) / 3


assert round(volume(HIGH), -1) == 250 and round(volume(LEVEL), -1) == 150


def ice(c, places, a=1.9):
    for x, y in places:
        c.rounded_rect(x, y, x + a, y + a, 0.3, fill="white", color=COLD, width=0.8)


def bowl_and_cup(c, level=5.6, ice_at=((-8.6, 4.2), (-6.2, 3.9), (-7.9, 1.8), (-5.5, 1.5), (4.0, 4.1), (6.5, 4.2), (3.7, 1.7), (6.0, 1.8))):
    """A bowl of 22 cm with ice water and in it a steel cup with 150 mL of warm water. The sizes are centimetres."""
    c.path([(-7.6, 0.2), (7.6, 0.2), (7.6 + 3.0 * (level - 0.2) / 8.2, level), (-7.6 - 3.0 * (level - 0.2) / 8.2, level)], closed=True, color=None, fill=tint(COLD, 0.72))
    ice(c, ice_at)
    c.path([(-10.9, 8.4), (-10.6, 8.4), (-7.6, 0.2), (7.6, 0.2), (10.6, 8.4), (10.9, 8.4)], width=1.6)
    c.path([(-BOTTOM, 0.4), (BOTTOM, 0.4), (TOP, 0.4 + HIGH), (-TOP, 0.4 + HIGH)], closed=True, color=None, fill="white")
    c.path([(-BOTTOM, 0.4), (BOTTOM, 0.4), (half(LEVEL), 0.4 + LEVEL), (-half(LEVEL), 0.4 + LEVEL)], closed=True, color=None, fill=tint(WARM_WATER, 0.6))
    c.path([(-TOP - 0.2, 0.4 + HIGH), (-TOP, 0.4 + HIGH), (-BOTTOM, 0.4), (BOTTOM, 0.4), (TOP, 0.4 + HIGH), (TOP + 0.2, 0.4 + HIGH)], width=1.6, color=STEEL)


def meter(c, tip, x_head, y_head, words="45.0"):
    """A kitchen thermometer: a thin probe and a display."""
    c.segment(tip, (x_head, y_head), width=2.0, color=STEEL)
    c.circle(tip, 0.24, fill=HOT, color=None)
    c.rounded_rect(x_head - 1.7, y_head, x_head + 1.7, y_head + 2.0, 0.3, fill="white", width=0.9)
    c.text((x_head, y_head + 1.0), words, gap=0, size="small")


@figure("f2-06-two-cups-table", size=(FULL, 2.6), kind="drawing",
        alt="A plastic bowl with water and cubes of ice. In it stands a steel cup with warm water. The ice water outside is about as high as the warm water inside. The probe of a "
            "thermometer goes into the cup and shows 45.0. A label says that the cup stands on the ground of the bowl.")
def table(c):
    c.view(-20, 22, -1.0, 14.4)
    c.segment((-14, 0), (14, 0), width=0.9)
    bowl_and_cup(c)
    meter(c, (0.3, 4.6), 1.1, 11.6)
    for words, p, q, side in (("plastic bowl", (-13.0, 8.6), (-10.3, 7.6), "left"), ("ice and cold water", (-13.0, 4.4), (-7.8, 4.2), "left"),
                              ("steel cup, one wall", (13.0, 10.2), (3.4, 8.0), "right"), ("150 mL of warm water", (13.0, 7.2), (2.4, 4.4), "right"),
                              ("both levels about equal", (13.0, 3.8), (9.4, 5.6), "right"), ("no lid", (-6.0, 11.4), (-1.6, 9.0), "left"),
                              ("thermometer", (5.2, 12.6), (2.9, 12.6), "right")):
        c.segment((p[0] + (0.3 if side == "left" else -0.3), p[1]), q, width=0.6, color="muted")
        c.text(p, words, pos=side, gap=0, size="small")
