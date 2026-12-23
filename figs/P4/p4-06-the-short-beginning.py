"""P4, Chapter 6, fig:nev-short-beginning. B in the first tenth of an hour for the ratio 100: the true curve and the short formula."""

from _p4_06 import GREY, HIDDEN, WIDE, course, frame, math, page

from chb.figlib import figure

R = 100
true = lambda t: 100 * course(1, 0, R, t)[1]           # noqa: E731
fast = lambda t: 100 * math.exp(-t) / R                # noqa: E731
assert round(true(0.01) / fast(0.01), 2) == 0.63 and true(0.05) / fast(0.05) > 0.99


@figure("p4-06-the-short-beginning", size=(WIDE, 2.5), kind="graph",
        alt="B in percent of the start against the time from 0 to 0.1 hours. The true curve rises from zero and reaches the broken line of the short formula, "
            "near 1 percent, after about 0.05 hours. A mark at 0.01 hours shows where it has 63 percent of the way.")
def beginning(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 0.1), (0, 1.2), (1.2, 0.9, 9.2, 5.5))
    f.axes("t", "\\text{B}", "h", "\\%", xticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1), xticklabels=["0", "0.02", "0.04", "0.06", "0.08", "0.10"],
           yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.3)
    f.curve(fast, 0, 0.1, color=GREY, width=0.9, dash="dashed")
    f.curve(true, 0, 0.1, color=HIDDEN, width=1.6)
    c.helper(f(0.01, 0), f(0.01, true(0.01)))
    c.point(f(0.01, true(0.01)), color=HIDDEN, r=2.4)
    c.label(f(0.01, true(0.01)), "t = 1/k_2", pos="right", gap=6, color=HIDDEN)
    c.text(f(0.045, 1.0), "short formula", pos="above", gap=3, color=GREY)
    c.text(f(0.05, 0.93), "true", pos="below", gap=3, color=HIDDEN)
