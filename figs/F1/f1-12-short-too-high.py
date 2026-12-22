"""F1, Chapter 12, fig:apx-short-too-high. The error of the short formula against the share that has split."""

from _f1_12 import EXACT, MORE, SHORT
from _f1_12c import SHARES, miss

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-12-short-too-high", size=(0.85 * FULL, 2.7), kind="graph",
        alt="The error of the short formula in percent against the split share from 0 to 50 percent. It starts at zero along a dashed straight line of slope "
            "one half and bends up above it, to 41 percent at the right end. Dots at 4.1, 12 and 34 percent have the errors 2.1, 6.8 and 23.")
def short_too_high(c):
    f = ph.Frame(c, (0, 50), (0, 42), box=(0, 0, 14.5, 8.0))
    f.axes("f", "", r"\%", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 10, 20, 30, 40), over=0.3)
    c.text((0.3, 8.6), "too high by, in percent", pos="right", gap=0)
    c.curve(f.fn(lambda x: x / 2, 0, 50), color=MORE, width=1.3, dash="dashed")
    c.curve(f.fn(lambda x: miss(x / 100), 0, 50), color=SHORT, width=1.8)
    for s in SHARES:
        c.points([f(100 * s, miss(s))], color=EXACT, r=3.0)
    c.label(f(100 * SHARES[4], miss(SHARES[4])), "23", pos="above left", gap=4, color=EXACT)
    c.label(f(100 * SHARES[3], miss(SHARES[3])), "6.8", pos="above left", gap=4, color=EXACT)
    c.label(f(46, 23), "f/2", pos="below right", gap=3, color=MORE)
