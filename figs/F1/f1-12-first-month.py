"""F1, Chapter 12, fig:apx-first-month. What is left of the polonium in 30 days: a straight line and the exponential."""

from _f1_12 import EXACT, SHORT, curve, line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-12-first-month", size=(FULL, 2.5), kind="graph",
        alt="A graph of the share of polonium that is left, from 0 to 1, against the time from 0 to 30 days. Two lines start at 1 and fall a little. "
            "They look like one line. At 30 days one is at 0.850 and the other at 0.860.")
def first_month(c):
    f = ph.Frame(c, (0, 30), (0, 1.0), box=(0, 0, 14.5, 7.6))
    f.axes("t", "", r"\mathrm{d}", "", xticks=(0, 10, 20, 30), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
    c.text((0.3, 8.0), "share that is left", pos="right", gap=0)
    c.curve(f.fn(curve, 0, 30), color=EXACT, width=1.6)
    c.curve(f.fn(line, 0, 30), color=SHORT, width=1.3)
    c.points([f(30, curve(30))], color=EXACT, r=2.4)
    c.points([f(30, line(30))], color=SHORT, r=2.4)
    c.text(f(30, curve(30) + 0.05), "exponential: 0.860", pos="right", gap=8, color=EXACT)
    c.text(f(30, line(30) - 0.05), "ruler: 0.850", pos="right", gap=8, color=SHORT)
