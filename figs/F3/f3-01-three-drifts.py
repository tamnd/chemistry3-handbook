"""F3, Chapter 1, fig:val-three-drifts. Three courses of the zero that fit the two weighings of the reference in NIST TN 1900, E1."""

from _f3_01 import READ, SPREAD, math

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

REF1, EMPTY, FULL_ONE, REF2 = 3.428, 3.436, 53.768, 3.476
RAW, DRIFT = FULL_ONE - EMPTY, REF2 - REF1
assert (f"{RAW:.3f}", f"{DRIFT:.3f}", f"{RAW - DRIFT:.3f}", f"{RAW - DRIFT / 3:.3f}") == ("50.332", "0.048", "50.284", "50.316")
assert (f"{RAW - DRIFT / 2:.3f}", f"{DRIFT / math.sqrt(12):.3f}") == ("50.308", "0.014")
COURSES = (("before weighing 2", (0, 48, 48, 48)), ("steady", (0, 16, 32, 48)), ("between 2 and 3", (0, 0, 48, 48)))


@figure("f3-01-three-drifts", size=(FULL, 2.4), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three graphs of the zero of the balance at the four weighings. All begin at 0 and end at 48 milligrams. In the first the "
            "zero rises before weighing 2, and the powder has 50.332 grams. In the second it rises steadily, 16 milligrams lie between "
            "weighings 2 and 3, and the powder has 50.316 grams. In the third all 48 milligrams come between 2 and 3, and the powder "
            "has 50.284 grams.")
def three_drifts(cs):
    for c, (words, zero) in zip(cs, COURSES, strict=True):
        f = ph.Frame(c, (0.7, 4.3), (0, 56))
        f.axes("", "", xticks=(1, 2, 3, 4), yticks=(0, 16, 32, 48), over=(0, 0))
        c.path([f(k + 1, z) for k, z in enumerate(zero)], color=READ, width=1.3, dash="dashed")
        for k, z in enumerate(zero):
            c.point(f(k + 1, z), color=READ, r=2.6, hollow=k in (1, 2))
        between = zero[2] - zero[1]
        if between:
            c.segment(f(2, zero[1]), f(3, zero[1]), color=SPREAD, width=0.7)
            c.arrow(f(3, zero[1]), f(3, zero[2] - 2), color=SPREAD, width=1.5)
        c.text(f(3.12, zero[1] + between / 2) if between else f(2.5, 41), f"{between} mg", pos="right" if between else "center",
               gap=0, color=SPREAD)
        c.text(f(0.7, 62), "Zero (mg)", pos="right", gap=0)
        c.text(f(2.5, -13), "weighing", pos="center")
        c.text(f(2.5, -22), f"{RAW - between / 1000:.3f} g", pos="center", color=SPREAD)
        c.caption = words
