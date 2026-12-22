"""F3, Chapter 7, fig:rep-problem-cover-of-two-u. The share of ranges of two standard uncertainties that hold the true value."""

from _f3_07 import RANGE, held

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SHARE = {n: 100 * held(2, n - 1) for n in range(2, 11)}
assert [round(SHARE[n]) for n in (2, 3, 4, 5, 10)] == [70, 82, 86, 88, 92]


@figure("f3-07-cover-of-two-u", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Dots for the number of ranges in 100 that hold the true value, against the number of readings from 2 to 10. They climb fast and "
            "then slowly: 70 for two readings, 82 for three, 86 for four, 88 for five and 92 for ten. All stay below a dashed line at 95.")
def cover_of_two_u(c):
    f = ph.Frame(c, (1, 10.6), (64, 100))
    f.axes("", "", xticks=list(range(2, 11)), yticks=[65, 70, 75, 80, 85, 90, 95, 100], over=(0.1, 0.1))
    c.path([f(1, 95), f(10.6, 95)], color="muted", width=0.8, dash="dashed")
    c.path([f(n, p) for n, p in SHARE.items()], color=RANGE, width=0.7)
    for n, p in SHARE.items():
        c.point(f(n, p), color=RANGE, r=2.6)
    c.text(f(1, 103), "of 100 ranges hold the true value", pos="right", gap=0)
    c.text(f(10.6, 57), "number of readings N", pos="left", gap=0)
