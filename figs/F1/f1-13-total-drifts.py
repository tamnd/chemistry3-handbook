"""F1, Chapter 13, fig:num-total-drifts. The chain in steps of 2 minutes, right and with one term forgotten."""

from _f1_13 import K1, K2, MINUS, PLUS, ROOT, chain

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GOOD = chain(2.0, 10)
BAD = [(1.0, 0.0, 0.0)]
for _ in range(10):                                    # what goes on to C is not taken out of B
    _a, _b, _c = BAD[-1]
    BAD.append((_a - 2 * K1 * _a, _b + 2 * K1 * _a, _c + 2 * K2 * _b))
assert [f"{sum(s):.3f}" for s in BAD[1:4]] == ["1.000", "1.060", "1.168"] and f"{sum(BAD[-1]):.2f}" == "2.66"


@figure("f1-13-total-drifts", size=(FULL, 2.5), kind="graph",
        alt="Two plots against the time from 0 to 20 minutes, with the shares of A, B and C and their sum. Left: B rises and falls, and the sum stays at 1. "
            "Right: B rises and does not fall, and the sum climbs from 1 to 2.7.")
def total_drifts(c):
    for x0, run, words in ((0, GOOD, "right"), (11.2, BAD, "one term forgotten")):
        f = ph.Frame(c, (0, 20), (0, 2.8), box=(x0, 0, x0 + 7.6, 6.2))
        f.axes("t", r"\mathrm{share}", "min", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 1, 2), over=0.2)
        for j, col, name in ((0, PLUS, "A"), (1, MINUS, "B"), (2, ROOT, "C")):
            c.curve([f(2 * i, s[j]) for i, s in enumerate(run)], color=col, width=1.1)
            c.points([f(2 * i, s[j]) for i, s in enumerate(run)], color=col, r=2.0)
            if j:
                c.text(f(20, run[-1][j] + (0.06 if j == 1 and run is GOOD else 0)), name, pos="right", gap=6, color=col)
            else:
                c.text(f(2.3, 0.84), name, pos="right", gap=4, color=col)
        c.curve([f(2 * i, sum(s)) for i, s in enumerate(run)], color="ink", width=1.6)
        c.points([f(2 * i, sum(s)) for i, s in enumerate(run)], color="ink", r=2.4)
        c.text(f(20, sum(run[-1])), "sum", pos="right", gap=6)
        c.text((x0 + 3.8, -1.45), words, pos="center")
    c.view(-1.0, 20.8, -1.8, 7.1)
