"""P4, Chapter 15, fig:clo-verdict. Four ratios, their mean with its interval, and the two forecasts."""

from _p4_15 import FULL, HIDDEN, HIGH, LOW, MID, NEW, OLD, RATIOS, frame, math, page, rings

from chb.figlib import figure


@figure("p4-15-verdict-with-a-number",
        size=(FULL, 2.35),
        aspect="auto",
        kind="graph",
        alt="A logarithmic scale of the ratio from 0.8 to 10. Two upright lines are the forecasts: 1 for the law of 2019 and 5.2 "
        "for that of 2025. Four rings, invented, lie at 4.89, 5.08, 5.19 and 6.15. Their mean is 5.31 with an interval from 4.5"
        " to 6.2, which holds 5.2 and not 1.")
def verdict_with_a_number(c):
    page(c, FULL, 2.35)
    lg = math.log10
    f = frame(c, (lg(0.8), lg(10)), (0, 3), (0.9, 1.3, 12.2, 5.0))
    xt = (1, 2, 3, 5, 10)
    f.axes("R", "", "", "", xticks=[lg(v) for v in xt], yticks=(), xticklabels=[str(v) for v in xt])
    for r, col, words in ((1, OLD, "2019: 1"), (5.2, NEW, "2025: 5.2")):
        c.segment(f(lg(r), 0), f(lg(r), 3), color=col, width=1.4)
        c.text(f(lg(r), 3) + (0, 0.3), words, pos="center", color=col)
    rings(c, f, [lg(r) for r in RATIOS], [2.2] * 4, color=HIDDEN, r=2.4)
    c.text(f(lg(4.5), 2.2), "four pairs (invented)", pos="left", gap=2, color="muted")
    a, b = f(lg(LOW), 1.0), f(lg(HIGH), 1.0)
    c.segment(a, b, color=HIDDEN, width=2.0)
    for q in (a, b):
        c.segment((q[0], q[1] - 0.15), (q[0], q[1] + 0.15), color=HIDDEN, width=1.4)
    c.point(f(lg(MID), 1.0), color=HIDDEN, r=2.8)
    c.text((a[0] - 0.1, a[1]), f"mean {MID:.1f}, from {LOW:.1f} to {HIGH:.1f}", pos="left", gap=2, color=HIDDEN)
    c.text((6.5, 0.3), "thin glass over strong glass", pos="center", color="muted")
