"""F3, Chapter 12, fig:awt-interval-of-hydrogen. The atomic weight of hydrogen in eight classes of materials, computed from the
lowest and the highest delta in table 3 of refs/usgsranges2002.yaml, with the interval of elements.yaml."""

from _f3_12 import HEAVY, INTERVAL, LIGHT, MEAN, OTHER, RANGES, bottom_axis, tint, weight

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HUE = {"sea water": LIGHT, "other natural water": LIGHT, "fruit juice and wine": LIGHT, "crude oil": OTHER, "methane": OTHER}
OLD = (1.00787, 1.00801)
assert weight(-813) < OLD[0] < weight(-531) and all(INTERVAL[0] < weight(d) < INTERVAL[1] for r in RANGES.values() for d in r)


@figure("f3-12-interval-of-hydrogen", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Eight bars over an axis of the atomic weight from 1.00783 to 1.00812. Sea water is a thin line at 1.00798. Other "
            "natural water runs from 1.00790 to 1.00800, juice and wine from 1.00797 to 1.00799, crude oil 1.00796 to 1.00797, "
            "methane 1.00790 to 1.00797, hydrogen in the air 1.00796 to 1.00801, hydrogen from the ground 1.00785 to 1.00794, "
            "hydrogen from a cylinder 1.00785 to 1.00797. All lie between two vertical lines at 1.00784 and 1.00811.")
def interval_of_hydrogen(c):
    n = len(RANGES)
    f = ph.Frame(c, (783, 812), (0, n + 0.3))
    def x(a):
        return 1e5 * (a - 1)
    bottom_axis(c, f, (784, 790, 795, 800, 805, 811), ("1.00784", "1.00790", "1.00795", "1.00800", "1.00805", "1.00811"), grid=False)
    c.polygon([f(784, 0), f(811, 0), f(811, n + 0.3), f(784, n + 0.3)], fill=tint(MEAN, 0.93), color=None)
    for v in (784, 811):
        c.path([f(v, 0), f(v, n + 0.3)], color=MEAN, width=1.4)
    c.text(f(797.5, n + 0.75), "interval of the table", color=MEAN)
    for k, (name, (lo, hi)) in enumerate(RANGES.items()):
        y, colour = n - k - 0.35, HUE.get(name, HEAVY)
        a, b = x(weight(lo)), x(weight(hi))
        c.polygon([f(a, y - 0.26), f(b, y - 0.26), f(b, y + 0.26), f(a, y + 0.26)], fill=tint(colour, 0.4), color=colour, width=0.8)
        c.text(f(b + 0.35, y), name, pos="right", gap=0, color=colour)
