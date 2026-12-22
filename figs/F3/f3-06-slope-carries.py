"""F3, Chapter 6, fig:prp-slope-carries. One curve and one step at two places. Moving: slope-carries."""

from math import exp

from _f3_06 import MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def curve(x):
    return 10 * (1 - exp(-x / 2))


STEP = 0.4
SIZES = [(curve(x + STEP) - curve(x - STEP)) / 2 for x in (1.0, 6.5)]
assert [f"{s:.2f}" for s in SIZES] == ["1.22", "0.08"]


@figure("f3-06-slope-carries", size=(FULL * 0.95, 2.4), panels=2, cols=2, aspect="auto", kind="graph",
        alt="The same rising curve two times. A step of plus or minus 0.4 at x equal to 1, where the curve is steep, gives plus or minus 1.22 at the side. "
            "The same step at 6.5, where it is flat, gives only 0.08.")
def slope_carries(cs):
    for c, x, s, words in zip(cs, (1.0, 6.5), SIZES, ("steep", "flat"), strict=True):
        f = ph.Frame(c, (0, 8.2), (0, 10.5))
        f.axes("", "", xticks=(0, 2, 4, 6, 8), yticks=(0, 5, 10), over=(0, 0))
        c.path([f(0.08 * i, curve(0.08 * i)) for i in range(101)], width=1.6)
        for p in (x - STEP, x + STEP):
            c.segment(f(p, 0), f(p, curve(p)), color=READ, width=0.8, dash="dashed")
            c.segment(f(p, curve(p)), f(0, curve(p)), color=MEAN, width=0.8, dash="dashed")
        c.segment(f(x - STEP, 0), f(x + STEP, 0), color=READ, width=3.4)
        c.segment(f(0, curve(x - STEP)), f(0, curve(x + STEP)), color=MEAN, width=3.4)
        c.point(f(x, curve(x)), r=2.8)
        c.text(f(x + (STEP + 0.2) * (1 if x < 4 else -1), 1.0), "± 0.40", pos="right" if x < 4 else "left", gap=0, color=READ)
        c.text(f(0.25, 6.6) if x < 4 else f(0.25, 8.3), f"± {s:.2f}", pos="right", gap=0, color=MEAN)
        c.caption = words
