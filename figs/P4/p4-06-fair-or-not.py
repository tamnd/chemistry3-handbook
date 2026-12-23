"""P4, Chapter 6, fig:nev-fair-or-not. The still picture of interactive/fair-or-not: way back 2, way on 2, first step 1."""

from _p4_06 import FULL, GREY, HIDDEN, USED, course, frame, page, exact, steady

from chb.figlib import figure

M = (1, 2, 2)                                          # 1/h
part = lambda t: M[0] / (M[1] + M[2]) * course(*M, t)[0]   # noqa: E731
assert steady(*M) == 0.5 and round(exact(*M), 3) == 0.438


@figure("p4-06-fair-or-not", size=(FULL, 2.6), kind="graph",
        alt="A and B against the time from 0 to 4 hours, for the constants 1, 2 and 2 per hour. The full line of B rises to 0.17 and falls slowly. The broken "
            "line of the steady state starts at 0.25, crosses the full line at its top and then runs below it.")
def fair(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 4), (0, 1.0), (1.0, 0.9, 12.4, 5.7))
    f.axes("t", "\\text{part of the start}", "h", "", xticks=range(5), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=["0", "0.25", "0.5", "0.75", "1"],
           over=0.3)
    f.curve(lambda t: course(*M, t)[0], 0, 4, color=USED)
    f.curve(lambda t: course(*M, t)[1], 0, 4, color=HIDDEN, width=1.9)
    f.curve(part, 0, 4, color=GREY, width=1.0, dash="dashed")
    c.label(f(1.0, course(*M, 1.0)[0]), "\\mathrm{A}", pos="above right", gap=2, color=USED)
    c.text(f(2.0, course(*M, 2.0)[1]), "true B", pos="above right", gap=3, color=HIDDEN)
    c.text(f(1.2, part(1.2)), "steady state", pos="below left", gap=4, color=GREY)
