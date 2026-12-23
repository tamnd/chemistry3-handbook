"""P4, Chapter 1, fig:rat-problem-battery-discharge. A constant current of 0.50 A for an hour: invented."""

from _p4_01 import USED, WIDE, frame, page

from chb.figlib import figure


@figure("p4-01-problem-battery-discharge", size=(WIDE, 2.05), kind="graph",
        alt="A current in ampere against the time from 0 to 60 minutes. The line is flat, halfway between the marks 0.4 and 0.6.")
def battery(c):
    page(c, WIDE, 2.05)
    f = frame(c, (0, 60), (0, 0.8), (1.25, 0.9, 9.3, 4.55))
    for y in (0.1, 0.3, 0.5, 0.7):
        c.segment(f(0, y), f(60, y), color="#DDE1E6", width=0.4)
    f.axes("t", "I", "min", "A", xticks=range(0, 61, 10), yticks=(0, 0.2, 0.4, 0.6, 0.8), yticklabels=["0", "0.2", "0.4", "0.6", "0.8"], over=0.25)
    c.segment(f(0, 0.5), f(60, 0.5), color=USED, width=1.8)
