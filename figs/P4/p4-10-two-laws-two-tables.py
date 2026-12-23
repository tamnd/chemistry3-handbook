"""P4, Chapter 10, fig:whl-two-laws. The rate per hydrogen against the halogen: a line for iodine, a root for bromine."""

import math

from _p4_10 import FORWARD, FULL, HIDDEN, ROOTED, STARTS, USED, dots, frame, page

from chb.figlib import figure


@figure("p4-10-two-laws-two-tables", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of the rate for each unit of hydrogen against the halogen. Left, iodine: a straight line through zero, and four times "
            "as much halogen gives four times the rate. Right, bromine: eight measured points on a curve that bends like a root, and four "
            "times as much gives twice the rate.")
def two(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 4.6), (0, 4.6), (0.75, 1.0, 5.1, 5.2))
    f.axes("\\text{iodine}", "\\text{rate}/[\\mathrm{H_2}]", "", "", xticks=range(5), yticks=range(5), over=0.25)
    f.curve(lambda x: x, 0, 4.5, color=FORWARD)
    for v in (1, 4):
        c.helper(f(v, 0), f(v, v))
        c.helper(f(0, v), f(v, v))
        c.point(f(v, v), color=FORWARD, r=2.2)
    c.text((2.9, 6.25), "iodine: 4 times gives 4 times", pos="center", color=FORWARD)
    g = frame(c, (0, 0.92), (0, 17), (8.0, 1.0, 11.9, 5.2))
    g.axes("\\text{bromine}", "1000\\,\\text{rate}/[\\mathrm{H_2}]", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(0, 5, 10, 15), over=0.25)
    g.curve(lambda b: ROOTED * math.sqrt(b), 0, 0.9, color=HIDDEN)
    for v in (0.2, 0.8):
        c.helper(g(v, 0), g(v, ROOTED * math.sqrt(v)))
        c.helper(g(0, ROOTED * math.sqrt(v)), g(v, ROOTED * math.sqrt(v)))
    dots(c, g, *zip(*STARTS, strict=True), USED)
    c.text((10.0, 6.25), "bromine: 4 times gives 2 times", pos="center", color=HIDDEN)
