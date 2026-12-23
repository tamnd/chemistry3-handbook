"""P4, Chapter 10, fig:whl-root. The start of eight series against the square root of the bromine."""

import math

from _p4_10 import HIDDEN, ROOTED, STARTS, USED, WIDE, dots, frame, page

from chb.figlib import figure


@figure("p4-10-root-of-bromine", size=(WIDE, 2.5), kind="graph",
        alt="The rate for each unit of hydrogen at the start of eight series, times 1000, against the square root of the bromine from 0 to 0.9. "
            "The eight points lie close to a straight line through zero with the slope 16.7.")
def root(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 1), (0, 17), (0.95, 0.95, 8.7, 5.5))
    f.axes("\\sqrt{\\text{bromine}}", "1000\\,\\text{rate}/[\\mathrm{H_2}]\\ \\text{(1/min)}", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1),
           yticks=(0, 5, 10, 15), over=0.25)
    f.curve(lambda s: ROOTED * s, 0, 0.95, color=HIDDEN)
    dots(c, f, [math.sqrt(b) for b, _ in STARTS], [r for _, r in STARTS], USED, r=2.2)
