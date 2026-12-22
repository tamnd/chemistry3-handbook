"""F3, Chapter 12, fig:awt-problem-place-of-a-bottle. The mean deltas of the rivers of eight states, and a bottle without a label.
Data: refs/usgsrivers2000.yaml."""

from _f3_12 import HEAVY, LIGHT, bottom_axis
from _f3_12_end import BOTTLE, PLACES

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f3-12-problem-place-of-a-bottle", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Eight rows of dots on an axis of delta from minus 180 to plus 20 per mill. From the top: Florida near minus 10, Ohio near minus 50, "
            "Michigan, California, Nevada, Colorado, Montana near minus 130 and Alaska from minus 168 to minus 113. A dashed line for the bottle "
            "stands at minus 125.")
def place_of_a_bottle(c):
    n = len(PLACES)
    f = ph.Frame(c, (-180, 60), (0, n + 0.6))
    ticks = (-150, -100, -50, 0)
    bottom_axis(c, f, ticks, [str(t).replace("-", "−") for t in ticks])
    c.path([f(BOTTLE, 0), f(BOTTLE, n + 0.1)], color=HEAVY, width=1.0, dash="dashed")
    c.text(f(BOTTLE, n + 0.45), "the bottle", color=HEAVY)
    for k, (name, values) in enumerate(PLACES.items()):
        y = n - k - 0.5
        c.text(f(16, y), name, pos="right", gap=0)
        for v in values:
            c.point(f(v, y), color=LIGHT, r=2.0)
    c.text(f(60, -1.45), "mean $\\delta$ of hydrogen in ‰", pos="left", gap=0)
