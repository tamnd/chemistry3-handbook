"""P4, Chapter 13, fig:jum-answer-line-dimer. The line of the dimer."""

from _p4_13 import FORWARD, WIDE, frame, page, rings

from chb.figlib import figure

REST = (10, 20, 40, 80)
RATE = [1000 / t for t in (25, 16.7, 10, 5.56)]        # 1,000 per second
LAW = lambda a: 20 + 2.0 * a
assert all(abs(LAW(a) - r) < 0.6 for a, r in zip(REST, RATE, strict=True))


@figure("p4-13-answer-line-dimer", size=(WIDE, 2.4), kind="graph",
        alt="A straight line of one over tau against the concentration of A at rest, through four open rings at 40, 60, 100 and 180 thousand per second. It starts at 20 thousand per second.")
def line(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 80), (0, 200), (1.2, 1.05, 8.6, 5.0))
    f.axes("[\\mathrm{A}]", "1/\\tau", "µmol/L", "1{,}000/s", xticks=(0, 20, 40, 60, 80), yticks=(0, 50, 100, 150, 200), over=0.3)
    f.curve(LAW, 0, 82, color=FORWARD, width=1.8)
    rings(c, f, REST, RATE, "ink", 2.4)
    c.text(f(47, 62), "slope: $4k_1$", pos="right", gap=0, color=FORWARD)
    c.text(f(6, 12), "start: $k_{-1}$", pos="right", gap=0, color=FORWARD)
