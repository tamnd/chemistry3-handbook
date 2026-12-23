"""P4, Chapter 2, fig:fad-excess-is-enough. ln A for three excesses, and the error of the constant against the excess."""

import math

from _p4_02 import FULL, HIDDEN, USED, dots, excess_ratio, frame, page, scarce

from chb.figlib import figure

M = (5, 8, 10, 20, 50, 100)


@figure("p4-02-excess-is-enough", size=(FULL, 2.45), kind="graph",
        alt="Left, the logarithm of A falls with time for 5, 10 and 100 times as much B. All three look straight, and with 5 times the line is the "
            "least steep. Right, the error in percent against the excess from 5 to 100. It is 10 percent at 5, 5 percent at 10, 2.4 at 20, "
            "1 at 50 and 0.5 at 100, and the dots lie on the line of the formula.")
def enough(c):
    page(c, FULL, 2.45)
    f = frame(c, (0, 3), (-3.35, 0), (1.0, 0.9, 5.4, 5.55))
    f.axes("k[\\mathrm{B}]_0t", "\\ln([\\mathrm{A}]/[\\mathrm{A}]_0)", xticks=range(4), yticks=range(-3, 1), yticklabels=["\u22123", "\u22122", "\u22121", "0"], over=0.2)
    for m, col, dash in ((100, "ink", "solid"), (10, USED, "dashed"), (5, HIDDEN, "solid")):
        f.curve(lambda t, m=m: math.log(scarce(m, t)), 0, 3, color=col, width=1.4, dash=dash)
        y = math.log(scarce(m, 3))
        c.text((5.5, f(3, y)[1] + {100: -0.12, 10: 0.0, 5: 0.12}[m]), f"{m}", pos="right", gap=1, tick=True, color=col)
    g = frame(c, (math.log10(4), 2.1), (0, 12), (8.5, 0.9, 12.4, 5.55))
    g.axes("m", "\\text{too small by}", "", "\\%", xticks=[math.log10(v) for v in (5, 10, 20, 50, 100)], xticklabels=["5", "10", "20", "50", "100"],
           yticks=(0, 2, 5, 10), over=0.2)
    g.curve(lambda x: 50 / 10 ** x, math.log10(4.2), 2.1, color="muted", width=1.0)
    dots(c, g, [math.log10(m) for m in M], [100 * (1 - excess_ratio(m)) for m in M])
