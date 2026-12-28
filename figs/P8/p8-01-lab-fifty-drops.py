from _p8 import EDGE, GLASS, GREY, METAL, STRUT, WATER, body, both, page, smooth, tint

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
RED = "#BE123C"


def cup(c, x, y, w, h, level):
    """A plastic cup from the side with water in it."""
    lean = 0.12 * w
    at = lambda t: w / 2 - lean * (1 - t)  # noqa: E731
    c.path([(x - at(0), y), (x + at(0), y), (x + at(level), y + level * h), (x - at(level), y + level * h)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    c.segment((x - at(level), y + level * h), (x + at(level), y + level * h), color=EDGE, width=0.8)
    c.path([(x - at(1), y + h), (x - at(0), y), (x + at(0), y), (x + at(1), y + h)], color=GLASS, width=1.8)


@figure("p8-01-lab-fifty-drops", size=(FULL, 3.4), kind="apparatus",
        alt="A table with three plastic cups, each with a label: lab, do not drink. The first stands on a pocket scale, and a hand "
            "syringe without a needle points straight down above it and lets a drop fall. The second holds cold water, the third "
            "warm water with a thermometer.")
def lab(c):
    page(c, FULL, 3.4)
    table = 0.95
    c.segment((0.2, table), (13.2, table), color=METAL, width=1.6)
    # the scale and its cup
    c.rounded_rect(1.0, table, 4.6, table + 0.6, 0.1, color="ink", width=1.0, fill=tint(METAL, 0.75))
    c.rounded_rect(2.1, table + 0.12, 3.5, table + 0.48, 0.03, color="ink", width=0.6, fill="white")
    c.text((2.8, table + 0.3), "0.00 g")
    cup(c, 2.8, table + 0.6, 2.4, 1.9, 0.3)
    # the syringe
    x, y = 2.8, 4.75
    c.path([(x - 0.3, y), (x + 0.3, y), (x + 0.3, y + 1.9), (x - 0.3, y + 1.9)], closed=True, color=None, fill=tint(WATER, 0.72),
           layer=BACK)
    c.path([(x - 0.3, y + 2.6), (x - 0.3, y), (x - 0.09, y - 0.12), (x - 0.09, y - 0.45)], color=GLASS, width=1.6)
    c.path([(x + 0.3, y + 2.6), (x + 0.3, y), (x + 0.09, y - 0.12), (x + 0.09, y - 0.45)], color=GLASS, width=1.6)
    for n in range(1, 6):
        c.segment((x + 0.3, y + 0.34 * n), (x + 0.14, y + 0.34 * n), color=GREY, width=0.7)
    c.path([(x - 0.3, y + 1.9), (x + 0.3, y + 1.9), (x + 0.3, y + 2.1), (x - 0.3, y + 2.1)], closed=True, color="ink", width=0.7,
           fill=tint(METAL, 0.2))
    c.path([(x - 0.12, y + 2.1), (x - 0.12, y + 3.3), (x + 0.12, y + 3.3), (x + 0.12, y + 2.1)], color=GREY, width=1.0)
    c.segment((x - 0.4, y + 3.3), (x + 0.4, y + 3.3), color=GREY, width=2.4)
    c.segment((x - 0.6, y + 2.6), (x + 0.6, y + 2.6), color=GLASS, width=2.2)
    body(c, both(smooth([(0, 0), (0.1, 0.03), (0.15, 0.13), (0.12, 0.24), (0.09, 0.32)]), x, y - 0.76), width=0.8)
    c.circle((x, 3.62), 0.13, color=EDGE, width=0.8, fill=tint(WATER, 0.5))
    # the two other cups
    cup(c, 7.3, table, 2.4, 1.9, 0.75)
    cup(c, 11.2, table, 2.4, 1.9, 0.75)
    c.path([(11.6, 1.3), (12.05, 4.6)], color=GLASS, width=4.0)
    c.path([(11.6, 1.3), (11.85, 3.1)], color=RED, width=1.4)
    # what is what
    for a, b in ((2.8, table + 1.75), (7.3, table + 0.95), (11.0, table + 0.95)):
        c.rounded_rect(a - 0.75, b - 0.42, a + 0.75, b + 0.42, 0.03, color="ink", width=0.6, fill="white")
        c.text((a, b + 0.18), STRUT + "lab, do", size="small")
        c.text((a, b - 0.2), STRUT + "not drink", size="small")
    c.text((2.8, 0.45), STRUT + "pocket scale")
    c.text((7.3, 0.45), STRUT + "cold water")
    c.text((11.2, 0.45), STRUT + "warm water, at most 50 °C")
    c.segment((x + 0.45, 5.9), (4.7, 6.3), color="muted", width=0.5)
    c.text((4.7, 6.3), STRUT + "syringe, never had a needle", pos="right", gap=2)
    c.segment((x + 0.2, 4.15), (4.7, 4.6), color="muted", width=0.5)
    c.text((4.7, 4.6), STRUT + "one drop in two seconds", pos="right", gap=2)
    c.text((12.0, 4.75), STRUT + "thermometer", pos="above", gap=2)
    c.text((8.6, 7.9), STRUT + "Drawn. Nobody has done it yet.", color="mutedtext")
