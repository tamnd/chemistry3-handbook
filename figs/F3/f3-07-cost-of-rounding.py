"""F3, Chapter 7, fig:rep-cost-of-rounding. The doubt after rounding against the step, both in units of the doubt before."""

import math

from _f3_07 import MEAN, READ, U, grown

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

PLACES = {5: "2.30008", 4: "2.3001", 3: "2.300", 2: "2.30"}
assert [round(grown(10 ** -k / U), 2) for k in PLACES] == [1.0, 1.0, 1.05, 3.33]


@figure("f3-07-cost-of-rounding", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A curve of the doubt after rounding against the size of the step, on a logarithmic axis from a hundredth of the doubt to "
            "twelve times the doubt. The curve is flat at 1 up to a step as large as the doubt and then climbs steeply. Four dots mark "
            "Rayleigh's mean written as 2.30008, 2.3001, 2.300 and 2.30.")
def cost_of_rounding(c):
    log = math.log10
    f = ph.Frame(c, (-2.3, 1.1), (0, 3.7))
    xt = [0.01, 0.1, 1, 10]
    f.axes("", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[0, 1, 2, 3], over=(0.02, 0.05), xat=0, yat=-2.3)
    c.text(f(-2.3, 4.0), "doubt after rounding, in units of u", pos="right", gap=0)
    c.text(f(1.1, -0.75), "step d of the rounding, in units of u", pos="left", gap=0)
    c.path([f(-2.3 + 3.36 * k / 120, grown(10 ** (-2.3 + 3.36 * k / 120))) for k in range(121)], color=MEAN, width=1.5)
    for k, word in PLACES.items():
        p = f(log(10 ** -k / U), grown(10 ** -k / U))
        c.point(p, color=READ, r=2.8)
        c.text(p, word, pos="left" if k == 2 else "above", gap=5, color=READ)
