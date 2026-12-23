"""P4, Chapter 6, fig:nev-error-steady-is-zero. The amount of B and its change, for the ratio 50."""

from _p4_06 import FULL, GREY, HIDDEN, course, frame, page, top, when

from chb.figlib import figure

R = 50
b = lambda t: 100 * course(1, 0, R, t)[1]              # noqa: E731
db = lambda t: course(1, 0, R, t)[0] - R * course(1, 0, R, t)[1]   # noqa: E731
assert round(100 * top(R), 2) == 1.85 and abs(db(when(R))) < 1e-9 and db(0) == 1 and abs(db(0.5)) < 0.02


@figure("p4-06-error-steady-is-zero", size=(FULL, 2.4), kind="graph",
        alt="Two graphs against the time from 0 to 1 hour. Left, B in percent of the start: it rises to 1.85 at once and falls slowly to 0.8. Right, the change of B in parts of the start "
            "per hour: it starts at 1, falls to zero within a tenth of an hour and stays just below zero.")
def zero(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 1), (0, 2.2), (1.0, 0.9, 5.8, 4.9))
    f.axes("t", "\\text{B}", "h", "\\%", xticks=(0, 0.5, 1), xticklabels=["0", "0.5", "1"], yticks=(0, 1, 2), over=0.3)
    f.curve(b, 0, 1, color=HIDDEN, width=1.6, n=400)
    c.text(f(0.55, 0.6), "small, but there", pos="center", color=HIDDEN)
    g = frame(c, (0, 1), (-0.1, 1.1), (7.7, 0.9, 12.5, 4.9))
    g.axes("t", "\\text{change of B}", "h", "1/\\text{h}", xticks=(0, 0.5, 1), xticklabels=["", "0.5", "1"], yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], xat=0, over=0.3)
    g.curve(db, 0, 1, color=GREY, width=1.6, n=400)
    c.text(g(0.55, 0.12), "nearly zero, not quite", pos="above", gap=2, color=GREY)
