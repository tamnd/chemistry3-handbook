"""P4, Chapter 15, fig:clo-plan. Still of the moving figure: two forecasts of a ratio with their bars."""

from _p4_15 import FULL, HIDDEN, NEW, OLD, frame, math, page

from chb.figlib import figure


@figure("p4-15-plan-the-run",
        size=(FULL, 2.2),
        aspect="auto",
        kind="graph",
        alt="A logarithmic scale of the ratio of two waits, from 0.5 to 20. One forecast stands at 1 and the other at 5, each with "
        "a short bar. The plan: five times less peroxide, a scatter of 10 percent, four pairs. The gap over the scatter is 23, "
        "and the plan decides.")
def plan_the_run(c):
    page(c, FULL, 2.2)
    lg = math.log10
    f = frame(c, (lg(0.5), lg(20)), (0, 3), (1.0, 1.3, 12.2, 5.0))
    xt = (0.5, 1, 2, 5, 10, 20)
    f.axes("R", "", "", "", xticks=[lg(v) for v in xt], yticks=(), xticklabels=[f"{v:g}" for v in xt])
    e = 2 * 0.1 * math.sqrt(2 / 4)
    for r, y, col, words in ((1, 2.0, OLD, "peroxide does not count"), (5, 1.0, NEW, "peroxide counts in full")):
        a, b = f(lg(r * math.exp(-e)), y), f(lg(r * math.exp(e)), y)
        c.segment(f(lg(r), 0), f(lg(r), y), color=col, width=0.7)
        c.segment(a, b, color=col, width=2.6)
        c.point(f(lg(r), y), color=col, r=2.6)
        c.text((b[0] + 0.1, b[1]) if r == 1 else (a[0] - 0.1, a[1]), words, pos="right" if r == 1 else "left", gap=2, color=col)
    assert round(math.log(5) / (e / 2)) == 23
    c.text((1.35, 5.25), "five times less peroxide, scatter 10 percent, 4 pairs", pos="right", gap=0, color="muted")
    c.text((12.6, 5.25), "$g$ = 23", pos="left", gap=0, color=HIDDEN)
    c.text((6.6, 0.3), "thin glass over strong glass", pos="center", color="muted")
