"""P8, Chapter 8: seven cups with more and more washing-up liquid, and a syringe low over a glass."""

from _p8_08 import BACK, EDGE, FULL, GLASS, GREY, METAL, WATER, figure, page, says, tint, words

DROPS = (0, 1, 2, 4, 8, 16, 32)
YELLOW = "#EAB308"


def cup(c, x, y, w, h, level, n):
    """A plastic cup from the side. The more drops of liquid, the stronger the colour, and the number stands on the cup."""
    at = lambda t: w / 2 * (0.78 + 0.22 * t)  # noqa: E731
    c.path([(x - at(0), y), (x + at(0), y), (x + at(level), y + level * h), (x - at(level), y + level * h)], closed=True, color=None,
           fill=tint(WATER, 0.72) if n == 0 else tint(YELLOW, 0.82 - 0.09 * DROPS.index(n)), layer=BACK)
    c.segment((x - at(level), y + level * h), (x + at(level), y + level * h), color=EDGE, width=0.8)
    c.path([(x - at(1), y + h), (x - at(0), y), (x + at(0), y), (x + at(1), y + h)], color=GLASS, width=1.6)
    c.rounded_rect(x - 0.36, y + 0.32, x + 0.36, y + 0.86, 0.04, color="ink", width=0.6, fill="white")
    words(c, x, y + 0.59, str(n))


@figure("p8-08-lab-count", size=(FULL, 3.1), kind="apparatus",
        alt="A table with seven plastic cups in a row, marked 0, 1, 2, 4, 8, 16 and 32 for the drops of washing-up liquid in them. Beside them "
            "stands a small glass. A syringe without a needle points straight down, a finger's width over the glass, and one drop falls.")
def count(c):
    page(c, FULL, 3.1)
    table = 1.55
    c.segment((0.15, table), (13.3, table), color=METAL, width=1.6)
    for k, n in enumerate(DROPS):
        cup(c, 0.85 + 1.36 * k, table, 1.18, 1.75, 0.7, n)
    words(c, 4.93, 1.1, "drops of washing-up liquid in 100 mL of tap water")
    words(c, 4.93, 0.62, "On each cup: LAB, DO NOT DRINK", colour="mutedtext")
    # the glass and the syringe
    x = 11.5
    c.path([(x - 0.8, table), (x + 0.8, table), (x + 0.8, table + 0.35), (x - 0.8, table + 0.35)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    c.path([(x - 0.8, table + 1.3), (x - 0.8, table), (x + 0.8, table), (x + 0.8, table + 1.3)], color=GLASS, width=1.8)
    y = 3.75
    c.path([(x - 0.27, y), (x + 0.27, y), (x + 0.27, y + 1.35), (x - 0.27, y + 1.35)], closed=True, color=None, fill=tint(YELLOW, 0.7), layer=BACK)
    for s in (-1, 1):
        c.path([(x + 0.27 * s, y + 2.0), (x + 0.27 * s, y), (x + 0.08 * s, y - 0.1), (x + 0.08 * s, y - 0.4)], color=GLASS, width=1.6)
    for n in range(1, 6):
        c.segment((x + 0.27, y + 0.32 * n), (x + 0.12, y + 0.32 * n), color=GREY, width=0.7)
    c.path([(x - 0.27, y + 1.35), (x + 0.27, y + 1.35), (x + 0.27, y + 1.53), (x - 0.27, y + 1.53)], closed=True, color="ink", width=0.7,
           fill=tint(METAL, 0.2))
    c.path([(x - 0.1, y + 1.53), (x - 0.1, y + 2.75), (x + 0.1, y + 2.75), (x + 0.1, y + 1.53)], color=GREY, width=1.0)
    c.segment((x - 0.36, y + 2.75), (x + 0.36, y + 2.75), color=GREY, width=2.4)
    c.segment((x - 0.55, y + 2.0), (x + 0.55, y + 2.0), color=GLASS, width=2.2)
    c.circle((x, y - 0.52), 0.11, color=EDGE, width=0.8, fill=tint(YELLOW, 0.6))
    c.circle((x, 2.45), 0.11, color=EDGE, width=0.8, fill=tint(YELLOW, 0.6))
    words(c, x, 1.1, "small glass")
    words(c, 10.7, 6.3, ["syringe,", "no needle"], pos="left")
    c.segment((10.75, 6.2), (11.15, 5.5), color="muted", width=0.5)
    words(c, 10.7, 4.4, ["count the drops from", "one mark to the next,", "2 mL"], pos="left")
    says(c, 13.3, 7.5, "drawn, nobody has done it yet")
