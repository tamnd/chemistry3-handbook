"""T3, Chapter 9, fig:dlt-rare-makes-weak. For one fixed test (finds 80 of 100, clears 80 of 100), the worth of a yes against how
common harm is. The rarer the harm, the weaker the yes: at one in ten a yes is worth 31 percent, at one in fifty only 7.5."""

from _t3 import RIGHT, WATER, page, says, words
from _t3_09 import ASK, Paper, value_curve
from chb.figlib import figure


@figure("t3-09-rare-makes-weak", size=(5.3, 2.9), kind="graph", aspect="auto",
        alt="A rising curve. Across: how common harm is, from rare on the left to common on the right, on a scale of powers of ten. "
            "Up: the worth of a yes, the share of alarms that are right, from 0 to 1. Two points are marked: at one harmful in fifty "
            "the worth is low, about 7.5 percent; at one in ten it is about 31 percent. The same test, worth less when harm is rarer.")
def rare(c):
    page(c, 5.3, 2.9)
    p = Paper(c, (2.4, 12.6), (1.7, 6.6), (0.01, 0.5), (0.0, 1.0), xlog=True)
    p.bottom([0.02, 0.1, 0.5], names=["1 in 50", "1 in 10", "1 in 2"], says="how common harm is")
    p.left([0.0, 0.25, 0.5, 0.75, 1.0], says="worth of a yes")
    f = value_curve()
    p.line(f, colour=ASK, width=1.6)
    for s, col, lab in ((0.02, WATER, "7.5 percent"), (0.1, RIGHT, "31 percent")):
        px, py = p.at(s, f(s))
        c.circle((px, py), 0.12, fill=col, color=col, width=1.0)
        words(c, px, py + 0.5, lab, colour=col, size="small")
    says(c, 12.6, 0.4, "computed for a test that finds 80 and clears 80 of 100")
