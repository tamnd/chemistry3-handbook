"""F2, Chapter 7, fig:cry-air-pushes. Many molecules above the liquid, few below the paper; the numbers of dots have the right ratio."""

from _f2_07 import DEEP, PALE, PAPER, PUSH, SAND, STEEL, WATER, bed, dots, falling, tint  # noqa: F401

from chb.figlib import WIDE, figure

ROOM, FLASK = 101.3, 2.34                                  # kPa: the air, and water vapour at 20 degrees
UP, DOWN = 130, 3
assert round(UP * FLASK / ROOM) == DOWN


@figure("f2-07-air-pushes-the-water", size=(WIDE, 2.7), kind="particles",
        alt="A tube in section. In the upper part are 130 dots of gas, and three large arrows push down on a layer of liquid. Under the liquid are fine grains, a sheet of paper and a plate with "
            "holes. The lower part is as large as the upper part and has only 3 dots, and one small arrow points up.")
def push(c):
    c.view(-5.8, 15.0, -6.6, 6.6)
    c.path([(-5, 0.4), (5, 0.4), (5, 1.5), (-5, 1.5)], closed=True, color=None, fill=DEEP)
    c.segment((-5, 1.5), (5, 1.5), color=WATER, width=0.8)
    c.path([(-5, -0.5), (5, -0.5), (5, 0.4), (-5, 0.4)], closed=True, color=None, fill=tint(WATER, 0.6))
    dots(c, lambda x, y: True, (-4.8, 4.8, -0.32, 0.32), 200, 0.13, 4, SAND)
    c.segment((-5, -0.6), (5, -0.6), color=PAPER, width=2.6)
    for k in range(-5, 5):
        c.path([(k + 0.15, -1.1), (k + 0.85, -1.1), (k + 0.85, -0.75), (k + 0.15, -0.75)], closed=True, fill=tint(STEEL, 0.4), color=None)
    c.path([(-5, 6.2), (-5, -6.2)], width=1.4)
    c.path([(5, 6.2), (5, -6.2)], width=1.4)
    dots(c, lambda x, y: min(abs(x - k) for k in (-3, 0, 3)) > 0.55 or y > 5.1, (-4.7, 4.7, 1.8, 6.1), UP, 0.11, 8, STEEL, 0.36)
    dots(c, lambda x, y: abs(x - 3) > 0.8, (-4.5, 4.5, -5.8, -1.7), DOWN, 0.11, 6, STEEL, 2.0)
    for x in (-3, 0, 3):
        c.arrow((x, 4.9), (x, 1.75), color=PUSH, width=2.6)
    c.arrow((3, -2.2), (3, -1.35), color=PUSH, width=1.0)
    for x, y in ((-2, -1.7), (1, -2.4), (-2, -3.6)):
        falling(c, (x, y), 0.2)
    c.text((5.6, 4.3), "air of the room", pos="right", gap=2)
    c.text((5.6, 3.2), "101.3 kPa", pos="right", gap=2)
    c.text((5.6, -2.9), "gas in the flask", pos="right", gap=2)
    c.text((5.6, -4.0), "2.3 kPa at best", pos="right", gap=2)
