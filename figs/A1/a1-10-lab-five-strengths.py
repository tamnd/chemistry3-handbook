"""A1, Chapter 10, fig:bee-lab-dichromate. Axes for the change of the slope a with the share of dichromate. Only 345 nm is drawn."""

from _a1_10 import ANALYTE, STRUT, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHARE = (0.90, 1.78, 2.62, 3.44, 4.23)
A345 = (10.608, 10.600, 10.596, 10.602, 10.602)
CHANGE = [100 * (a / A345[0] - 1) for a in A345]
assert f"{CHANGE[-1]:.2f}" == "-0.06"


@figure("a1-10-lab-five-strengths", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Axes with the change of the slope in percent, from minus 0.5 to 2, against the share of the chromium that sits in dichromate, from 0 to 5 percent. Five points for 345 nm "
            "lie close to zero. The rest is free for the reader.")
def five(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (0, 5), (-0.5, 2), box=(1.5, 1.35, W - 0.3, 7.5))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), xticklabels=("0", "1", "2", "3", "4", "5"), yticks=(-0.5, 0, 0.5, 1.0, 1.5, 2.0),
           yticklabels=("$-0.5$", "0", "0.5", "1", "1.5", "2"), grid=True)
    c.segment(f(0, 0), f(5, 0), color="ink", width=0.9)
    for p in f.pts(SHARE, CHANGE):
        c.circle(p, 0.1, fill=ANALYTE, color=None)
    c.text(f(4.35, 0.16), STRUT + "345 nm", pos="right", color=ANALYTE)
    c.text((W - 0.3, 0.35), STRUT + "chromium in the ion with two chromium atoms, percent", pos="left", color="mutedtext")
    c.text((0.15, 7.9), STRUT + "change of $a$ since the first row, percent", pos="right", color="mutedtext")
