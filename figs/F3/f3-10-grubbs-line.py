"""F3, Chapter 10, fig:odd-grubbs-line. The limit of the test of Grubbs against N, with the three tests of the flour."""

import math

from _f3_10 import FAR, READ, TESTS, frame, limit

from chb.figlib import FULL, figure

NS = (3, 5, 10, 20, 50, 100)
KEEP = [3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 65, 80, 100]


@figure("f3-10-grubbs-line", size=(FULL, 2.9), kind="graph",
        alt="The limit of the test against the number of readings, from 3 to 100. The line for 5 percent rises from 1.15 to 3.38, and "
            "the dashed line for 1 percent runs a little higher, to 3.75. Three dots of the flour: 28.95 at 4.66, far above both "
            "lines; 5.28 at 3.02, between them; and 2.2 at 1.72, far below.")
def grubbs_line(c):
    f = frame(c, (math.log(2.8), math.log(110)), (0.8, 5), (0, 0, 11.5, 6.2), x="N", y="G", xticks=[math.log(n) for n in NS],
              xticklabels=[str(n) for n in NS], yticks=[1, 2, 3, 4, 5])
    for share, dash, width in ((0.05, "solid", 1.5), (0.01, "dashed", 1.0)):
        c.path([f(math.log(n), limit(n, share)) for n in KEEP], color="ink", width=width, dash=dash)
    c.text(f(math.log(62), limit(62)), "5 percent", pos="below right", gap=5)
    c.text(f(math.log(60), limit(60, 0.01)), "1 percent", pos="above left", gap=5)
    for (n, g), name, side in zip(TESTS, ("28.95", "5.28", "2.2"), ("right", "right", "right"), strict=True):
        c.point(f(math.log(n), g), color=FAR if g > limit(n) else READ, r=3.2)
        c.label(f(math.log(n), g), name, pos=side, color=FAR if g > limit(n) else READ, gap=7)
