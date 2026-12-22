"""F3, Chapter 12, fig:awt-delta-to-weight. The atomic weight of hydrogen against delta near the standard water, with the
uncertainty of the juice carried from one axis to the other."""

from _f3_12 import DELTA, LIGHT, MEAN, OTHER, STEP, U_DELTA, tint, weight

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def last(d):
    """The atomic weight less 1.00797, in millionths."""
    return 1e6 * (weight(d) - 1.00797)


assert f"{last(16.2):.1f}" == "14.3" and f"{last(-16.8):.1f}" == "9.1"
assert max(abs(weight(d) - weight(0) - STEP * d) for d in range(-30, 31)) < 1e-9


@figure("f3-12-delta-to-weight", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph of the atomic weight against delta from minus 30 to plus 30 per mill, a straight line from 1.0079770 to "
            "1.0079864. Tap water is at minus 16.8 and 1.0079791, the standard at 0 and 1.0079817, juice at 16.2 and 1.0079843. "
            "A band of 1.7 per mill on each side of the juice turns the corner at the line and meets the other axis as a band "
            "of three units of the seventh decimal on each side.")
def delta_to_weight(c):
    f = ph.Frame(c, (-30, 30), (6, 18))
    f.axes("\\delta", "", xunit="‰", xticks=range(-30, 31, 10), yticks=(6, 8, 10, 12, 14, 16),
           yticklabels=[f"1.0079{70 + v}" for v in (6, 8, 10, 12, 14, 16)], over=(0, 0))
    c.text(f(-30, 18.7), "atomic weight of hydrogen", pos="right", gap=0)
    a, b = DELTA["juice"] - U_DELTA, DELTA["juice"] + U_DELTA
    c.polygon([f(a, 6), f(b, 6), f(b, last(b)), f(-30, last(b)), f(-30, last(a)), f(a, last(a))], fill=tint(OTHER, 0.75),
              color=None)
    c.path([f(-30, last(-30)), f(30, last(30))], color=MEAN, width=1.4)
    for d, name, colour, pos in ((DELTA["tap"], "tap water", LIGHT, "right"), (0, "standard water", "ink", "right"),
                                 (DELTA["juice"], "juice", OTHER, "right")):
        c.point(f(d, last(d)), color=colour, r=2.9)
        c.text(f(d + 1.4, last(d) - 0.75), name, pos=pos, gap=0, color=colour)
    c.text(f(20.5, 7.2), "$\\pm$1.7 ‰", color=OTHER)
    c.text(f(-13, 15.4), "$\\pm$0.0000003", color=OTHER)
