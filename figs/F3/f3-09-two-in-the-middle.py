"""F3, Chapter 9, fig:fit-two-in-the-middle. Four fillings at each end and two in the middle: which bend the two can show."""

import math

from _f3_09 import LINE, READ, REST, frame, near, tint

from chb.figlib import FULL, figure

U = 0.058                                                             # the scatter of one filling, in grams
TWO, EIGHT = U / math.sqrt(2), U / math.sqrt(8)
BOTH = math.hypot(TWO, EIGHT)
assert near(TWO, 0.041, 3) and near(EIGHT, 0.021, 3) and near(BOTH, 0.046, 3)
assert 0.1 > 2 * BOTH and 0.03 < BOTH


@figure("f3-09-two-in-the-middle", size=(FULL, 2.4), panels=2, cols=2, kind="graph",
        alt="Mass minus line against the mark, twice, with a pale band of 0.046 gram to each side of zero. Left, a bend of 0.1 gram: "
            "the dashed curve and its point in the middle hang far below the band. Right, a bend of 0.03 gram: the curve and its point stay inside the "
            "band.")
def two_in_the_middle(*cs):
    for c, bend, name in zip(cs, (0.10, 0.03), ("a bend of 0.1 g shows", "a bend of 0.03 g does not"), strict=True):
        f = frame(c, (0, 11), (-0.14, 0.09), (0, 0, 5.8, 3.9), x="V", y="d", xunit="mL", yunit="g", xticks=(1, 5.5, 10),
                  yticks=(-0.1, -0.05, 0, 0.05), xat=-0.14)
        c.polygon([f(0.3, -BOTH), f(10.7, -BOTH), f(10.7, BOTH), f(0.3, BOTH)], fill=tint(READ, 0.8), color=None)
        c.segment(f(0.3, 0), f(10.7, 0), color=LINE, width=1.1)
        c.path([f(1 + 0.09 * k, -bend * (1 - ((1 + 0.09 * k - 5.5) / 4.5) ** 2)) for k in range(101)], color=REST, width=1.2, dash="dashed")
        f.point(1, 0, color=READ, r=2.4)
        f.point(10, 0, color=READ, r=2.4)
        f.point(5.5, -bend, color=REST, r=2.6)
        c.caption = name
