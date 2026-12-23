"""P3, Chapter 4, fig:one-lab-mix-and-count. The lab in three pictures."""

import math

from _p3_04 import COLD, GREY, HEAT, STOCK, lines, page, say, thermometer, tint

from chb.figlib import FULL, figure

H = 2.55


def paper(c, x, y, colour=None, level=0.0, double=False, s=1.0):
    """A paper cup, narrow at its foot, with water up to `level` of its height."""
    w = lambda z: (0.62 + 0.24 * z) * s
    h = 2.1 * s
    if double:
        c.path([(x - w(1) - 0.16, y + h - 0.35), (x - w(0) - 0.16, y - 0.16), (x + w(0) + 0.16, y - 0.16), (x + w(1) + 0.16, y + h - 0.35)], color=STOCK, width=1.4)
    if level:
        c.polygon([(x - w(0), y), (x + w(0), y), (x + w(level), y + level * h), (x - w(level), y + level * h)], fill=tint(colour, 0.65), color=None)
        c.segment((x - w(level), y + level * h), (x + w(level), y + level * h), color=colour, width=0.8)
    c.path([(x - w(1), y + h), (x - w(0), y), (x + w(0), y), (x + w(1), y + h)], color=STOCK, width=1.4)


@figure("p3-04-lab-mix-and-count", size=(FULL, H), kind="drawing",
        alt="Three pictures. 1: a paper cup with 100 grams of cold water beside a double paper cup with 100 grams of warm water, and an arrow from the first to the second. 2: a spoon goes round in the double cup. 3: the "
            "double cup with a thermometer in it and a clock beside it.")
def lab(c):
    page(c, FULL, H)
    for x in (5.55, 9.35):
        c.segment((x, 0.4), (x, 6.3), color="mutedtext", width=0.4, dash="dashed")
    y = 1.75
    paper(c, 1.05, y, COLD, 0.42, s=0.95)
    paper(c, 4.05, y, HEAT, 0.42, True)
    c.path([(1.05 + 1.5 * (1 - math.cos(math.radians(a))), 4.15 + 0.95 * math.sin(math.radians(a))) for a in range(0, 181, 9)], color=COLD, width=1.6, arrow="->")
    say(c, 1.05, 1.1, "100 g, cold", COLD)
    say(c, 4.05, 1.1, "100 g, 50 °C", HEAT)
    say(c, 2.6, 5.95, "1")
    paper(c, 7.45, y, GREY, 0.8, True)
    c.segment((7.55, 2.2), (8.35, 5.4), color=STOCK, width=2.2)
    c.path([(7.45 + 0.95 * math.cos(math.radians(a)), 4.55 + 0.24 * math.sin(math.radians(a))) for a in range(200, 500, 10)], color=GREY, width=1.2, arrow="->")
    say(c, 7.45, 1.1, "stir ten times")
    say(c, 7.45, 5.95, "2")
    paper(c, 10.65, y, GREY, 0.8, True)
    thermometer(c, 10.65, 2.15, 3.1, 0.35)
    c.circle((12.65, 4.1), 0.68, color=STOCK, fill="white", width=1.3)
    for a in range(0, 360, 30):
        u = (math.sin(math.radians(a)), math.cos(math.radians(a)))
        c.segment((12.65 + 0.54 * u[0], 4.1 + 0.54 * u[1]), (12.65 + 0.62 * u[0], 4.1 + 0.62 * u[1]), color=STOCK, width=0.7)
    c.segment((12.65, 4.1), (12.65, 4.58), color=STOCK, width=1.2)
    c.segment((12.65, 4.1), (12.98, 4.1), color=STOCK, width=1.7)
    say(c, 11.4, 1.1, "wait for an hour")
    say(c, 11.4, 5.95, "3")
    for x, rows in ((2.6, ("two cups",)), (7.45, ("one number",)), (11.4, ("will it part again?",))):
        lines(c, x, 0.45, rows, "mutedtext")
