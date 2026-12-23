"""A1, Chapter 14, fig:qua-range. What a titration with iodine finds as a part of what was there, from 1 mg to 1 g."""

import math

from _a1_14 import ANALYTE, RIGHT, WRONG, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

M, C = 176.1, 0.050                                  # g/mol of vitamin C, mol/L of iodine
DROP, FULL_ONE = 0.05 * C * M, 50 * C * M            # mg for one drop and for the whole burette
assert round(DROP, 2) == 0.44 and round(FULL_ONE) == 440


@figure("a1-14-range-with-two-ends", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Found divided by true against the true amount from 1 mg to 1000 mg, in steps of ten. With one drop too many the curve begins at 1.44 for 1 mg, falls to 1.04 at 10 mg and lies on 1 at 100 mg. From "
            "440 mg on it falls, because the burette is empty, to 0.44 at 1000 mg. The part from 44 to 440 mg is marked as good to 1 percent.")
def ends(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 3), (0, 1.6), box=(1.3, 1.15, 12.6, 5.3))
    a, b = math.log10(100 * DROP), math.log10(FULL_ONE)
    p, q = f(a, 0), f(b, 1.6)
    c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], fill=tint(RIGHT, 0.88), color=None)
    f.axes("", "", "", "", xticks=(0, 1, 2, 3), xticklabels=("1", "10", "100", "1000"), yticks=(0, 0.5, 1.0, 1.5), grid=True)
    c.segment(f(0, 1), f(3, 1), color="muted", width=1.0, dash="dashed")
    xs = [3 * k / 300 for k in range(301)]
    c.curve(f.pts(xs, [min(1 + DROP / 10 ** x, FULL_ONE / 10 ** x) for x in xs]), color=ANALYTE, width=2.4)
    words(c, tuple(f(0.33, 1.36)), "one drop too many", pos="right", colour=ANALYTE)
    words(c, tuple(f(2.83, 0.32)), "burette", colour=WRONG)
    words(c, tuple(f(2.83, 0.15)), "empty", colour=WRONG)
    words(c, tuple(f((a + b) / 2, 0.2)), "good to 1 \\%", colour=RIGHT)
    words(c, (1.45, 5.72), "found, divided by true", pos="right", colour="mutedtext")
    words(c, (12.6, 0.3), "vitamin C in the flask, mg", pos="left", colour="mutedtext")
