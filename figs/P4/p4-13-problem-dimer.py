"""P4, Chapter 13, fig:jum-problem-dimer. Four records of 2 A <=> A2 to read."""

from _p4_13 import BACK, FORWARD, HIDDEN, USED, WIDE, frame, math, page

from chb.figlib import figure

REST = (10, 20, 40, 80)                                # µmol/L of A at rest
TAUS = [1e6 / (4 * 5e8 * a * 1e-6 + 2e4) for a in REST]
assert [round(t, 1) for t in TAUS] == [25.0, 16.7, 10.0, 5.6]


@figure("p4-13-problem-dimer", size=(WIDE, 2.9), kind="graph",
        alt="Four exponentials of what is left of a push against time up to 50 microseconds, for 10, 20, 40 and 80 micromoles of A in a litre. A dashed line marks 37 percent. The more A, the faster the fall.")
def four(c):
    page(c, WIDE, 2.9)
    f = frame(c, (0, 50), (0, 100), (1.2, 1.05, 9.3, 6.2))
    f.axes("t", "\\mathrm{left\\ of\\ the\\ push}", "µs", "\\%", xticks=range(0, 51, 10), yticks=range(0, 101, 20), over=0.3)
    f.curve(lambda t: 36.8, 0, 50, color="muted", width=1.0, dash="dashed")
    c.text(f(49.5, 41.5), "37 percent", pos="left", gap=0, color="muted")
    for i, (a, tau, colour) in enumerate(zip(REST, TAUS, (USED, FORWARD, HIDDEN, BACK), strict=True)):
        f.curve(lambda t, q=tau: 100 * math.exp(-t / q), 0, 50, color=colour, width=1.8, n=300)
        c.text(f(27, 86 - 8 * i), f"{a} µmol/L", pos="right", gap=0, color=colour)
        c.segment(f(23, 86 - 8 * i), f(26, 86 - 8 * i), color=colour, width=1.8)
