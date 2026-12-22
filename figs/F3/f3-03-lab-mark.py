"""F3, Chapter 3, fig:sca-lab-mark. Where to read a syringe: the edge of the seal that touches the water."""

from _f3_03 import MEAN, READ, tint

from chb.figlib import WIDE, figure

STEP = 0.2                                             # mL, from mark to mark, as in volume P1, Chapter 2


def y(v):
    return -4.0 * (v - 10)


@figure("f3-03-lab-mark", size=(WIDE, 2.6), kind="apparatus",
        alt="A close view of a barrel with its tip up. The marks run from 9.2 to 11 millilitres, with a long mark at 10. "
            "Water is above, the dark seal of the plunger is below. The upper edge of the seal is at the mark of 10. An eye "
            "at the height of this mark looks straight at it. A second eye, higher up, looks down along a slanted line and "
            "meets the scale at another place.")
def lab_mark(c):
    w, lo, hi = 3.4, y(11.0), y(9.2)
    c.polygon([(-w, y(10)), (w, y(10)), (w, hi), (-w, hi)], color=None, fill=tint(READ, 0.72))
    c.polygon([(-w, y(10)), (w, y(10)), (w, y(10.35)), (-w, y(10.35))], color=None, fill="muted")
    c.polygon([(-0.9, y(10.35)), (0.9, y(10.35)), (0.9, lo), (-0.9, lo)], width=0.8, fill="white")
    for s in (-1, 1):
        c.segment((s * w, lo), (s * w, hi), width=2.0)
    for k in range(46, 56):
        long = k % 5 == 0
        if y(k * STEP) - 0.01 > hi:
            continue
        c.segment((-w, y(k * STEP)), (-w + (1.6 if long else 0.9), y(k * STEP)), width=1.0)
    c.text((-w - 0.3, y(10)), "10", pos="left", gap=2)
    c.text((0.9, y(9.55)), "water")
    c.text((w + 0.4, y(10.18)), "seal of the plunger", pos="right", gap=2)
    c.segment((-9.6, 0), (-5.2, 0), color=MEAN, width=1.2, dash="dashed")
    c.text((-9.6, 0), "eye here", pos="left", color=MEAN)
    c.segment((-9.6, y(9.35)), (0, y(10)), color="ink", width=1.0, dash="dotted")
    c.text((-9.6, y(9.35)), "not here", pos="left", color="muted")
