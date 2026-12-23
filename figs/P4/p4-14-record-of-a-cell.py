"""P4, Chapter 14, fig:osc-record. Thirty seconds of run 1 of the open record."""

from _p4_14 import FORMED, FULL, frame, page, stretch, trace

from chb.figlib import figure


@figure("p4-14-record-of-a-cell", size=(FULL, 2.4), kind="graph",
        alt="A voltage in millivolts against the time from 600 to 630 seconds. It rises steeply to about 720, falls fast to about 610, stays there for a "
            "moment, falls on to about 590 and rises again. Six such rounds stand side by side.")
def record(c):
    page(c, FULL, 2.4)
    t, v = stretch(1, 600, 630)
    f = frame(c, (600, 630), (560, 740), (1.5, 1.0, 12.6, 5.1))
    f.axes("t", "U", "s", "mV", xticks=range(600, 631, 5), yticks=(560, 600, 640, 680, 720), over=0.2)
    trace(c, f, t, v, color=FORMED, width=1.5)
