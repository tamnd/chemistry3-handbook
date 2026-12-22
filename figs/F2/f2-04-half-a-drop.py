"""F2, Chapter 4, fig:wei-half-a-drop. Half a drop is let out, touched off at the wall and rinsed down."""

import math

from _f2_04 import STEEL, WATER, tint
from _f2_04_burette import lower_end

from chb.figlib import FULL, figure

HALF = 25.0                              # mm3, half of a drop of 0.05 mL
RB = (3 * HALF / (4 * math.pi)) ** (1 / 3)
assert abs(RB - 1.81) < 0.01


def wall(c, x, y):
    """The wall of a flask: the neck down to y, then the slope, with the solution at the floor."""
    c.path([(-13, -13.5), (x + (y + 13.5) * 0.33, -13.5), (x + (y + 17) * 0.33, -17), (-13, -17)], closed=True, fill=tint(WATER, 0.6), color=None)
    c.segment((-13, -13.5), (x + (y + 13.5) * 0.33, -13.5), color=WATER, width=0.9)
    c.path([(x, 13), (x, y), (x + (y + 17) * 0.33, -17)], width=2.4, color=STEEL)


@figure("f2-04-half-a-drop", size=(FULL, 2.6), panels=3, kind="apparatus",
        alt="The tip of a burette inside the neck of a flask, three times. A: the tap was open for a moment and a small drop hangs from the tip. B: the wall "
            "of the flask touches the tip and takes the small drop. C: a thin jet of water from a wash bottle rinses the wall down into the solution.")
def half_a_drop(a, b, d):
    for c, cap in ((a, "half a drop hangs"), (b, "the wall takes it"), (d, "water rinses it down")):
        c.view(-14, 14, -17.5, 14)
        c.caption = cap
    wall(a, 6.4, -4)
    lower_end(a, 0, 0, top=13, tap=False)
    a.path([(-0.6, 0), *[(RB * math.cos(math.radians(t)), -1.95 + RB * math.sin(math.radians(t))) for t in range(130, 411, 10)], (0.6, 0)],
           closed=True, fill=tint(WATER, 0.45), color=WATER, width=0.8)
    # the flask leans, so that its neck meets the end of the tip and nothing else
    b.path([(-13, -13.5), (-0.35, -13.5), (-0.2, -17), (-13, -17)], closed=True, fill=tint(WATER, 0.6), color=None)
    b.segment((-13, -13.5), (-0.35, -13.5), color=WATER, width=0.9)
    b.path([(5.3, 13), (0.95, 0), (-0.8, -5.2), (-0.2, -17)], width=2.4, color=STEEL)
    lower_end(b, 0, 0, top=13, tap=False)
    wall(d, 1.1, 11)
    lower_end(d, -7, 3, top=11, tap=False)
    b.path([(0.15, -0.9), (-1.15, -4.8)], color=WATER, width=3.4)
    d.path([(-12.5, -5.0), (-8.5, -4.4)], width=3.4, color=STEEL)
    d.path([(-8.3, -4.35), (0, -3.6), (5.0, -4.2)], color=WATER, width=1.1)
    d.path([(5.2, -4.4), (7.8, -12.6)], color=WATER, width=2.6, arrow="->")
    d.text((-13.5, -7.6), "wash bottle", pos="right", gap=0)
