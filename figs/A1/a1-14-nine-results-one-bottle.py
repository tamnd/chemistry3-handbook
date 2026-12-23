"""A1, Chapter 14, fig:qua-nine. Vitamin C in the serum S38:4 as nine laboratories found it."""

from statistics import mean, median, stdev

from _a1_14 import ANALYTE, page, serum, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LABS = serum()
FOUND = {k: float(r["s4"]) for k, r in LABS.items()}
assert (len(FOUND), median(FOUND.values()), round(mean(FOUND.values()), 1), round(stdev(FOUND.values()), 1)) == (9, 57.2, 58.4, 6.3)


@figure("a1-14-nine-results-one-bottle", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Nine points beside each other, one for each laboratory, on a scale from 50 to 75 micromol of vitamin C in a litre. The line of the median is at 57.2. Seven points lie between 52.8 and 57.8, the point of MJ is at 62.2 "
            "and the point of MI at 73.3.")
def nine(c):
    page(c, FULL, 2.2)
    f = ph.Frame(c, (0.4, 9.6), (48, 75), box=(1.2, 0.95, 11.4, 4.95))
    f.axes("", "", "", "", xticks=(), yticks=(50, 55, 60, 65, 70, 75), grid=True, over=0.05)
    c.segment(f(0.4, 57.2), f(9.6, 57.2), color="ink", width=1.4)
    words(c, tuple(f(9.6, 57.2) + (0.15, 0)), "median 57.2", pos="right")
    for k, (lab, v) in enumerate(FOUND.items()):
        c.segment(f(k + 1, 57.2), f(k + 1, v), color=ANALYTE, width=0.8)
        c.circle(f(k + 1, v), 0.12, n=24, fill=ANALYTE, color=None)
        words(c, (f(k + 1, 48)[0], 0.6), lab)
        words(c, tuple(f(k + 1, v) + (0, 0.35 if v >= 57.2 else -0.35)), f"{v:.1f}")
    words(c, (1.2, 5.25), "vitamin C found, µmol/L", pos="right", colour="mutedtext")
    words(c, (11.55, 0.6), "laboratory", pos="right", colour="mutedtext")
