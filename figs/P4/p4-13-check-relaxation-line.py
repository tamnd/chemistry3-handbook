"""P4, Chapter 13, fig:jum-check-relaxation-line. A line to read: start 4,000, 12,000 at 2.0 mmol/L."""

from _p4_13 import FORWARD, WIDE, frame, page, rate_home, rings

from chb.figlib import figure

LAW = lambda s: rate_home(s / 1000, 4e6, 4e3)
assert round(LAW(0)) == 4000 and round(LAW(2)) == 12000


@figure("p4-13-check-relaxation-line", size=(WIDE, 2.55), kind="graph",
        alt="A straight line of one over tau against the sum of A and B from zero to 2 millimoles in a litre, with five open rings on it. It starts at 4,000 per second and reaches 12,000 per second.")
def check(c):
    page(c, WIDE, 2.55)
    f = frame(c, (0, 2), (0, 12000), (1.5, 1.05, 7.9, 5.4))
    f.axes("[\\mathrm{A}] + [\\mathrm{B}]", "1/\\tau", "mmol/L", "1/s", xticks=(0, 0.5, 1.0, 1.5, 2.0), yticks=range(0, 12001, 2000),
           yticklabels=["0", "2{,}000", "4{,}000", "6{,}000", "8{,}000", "10{,}000", "12{,}000"], over=0.3)
    f.curve(LAW, 0, 2, color=FORWARD, width=1.8)
    s = (0.25, 0.5, 1.0, 1.5, 2.0)
    rings(c, f, s, [LAW(v) for v in s], "ink", 2.3)
    c.text(f(1.35, 2600), "invented points", pos="center", color="muted")
