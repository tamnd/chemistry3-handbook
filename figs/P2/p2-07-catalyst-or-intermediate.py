"""P2, Chapter 7, fig:cat-catalyst-or-intermediate. A model cycle in two steps: A + cat -> X, and X -> P + cat. The constants are
chosen so that one can see X. The curves come from small steps in time."""

from _p2_07 import MARK, PEROXIDE, RED

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

A0, CAT0, K1, K2 = 1.00, 0.20, 0.15, 0.10              # mmol/L, mmol/L, L/(mmol s), 1/s
END, DT = 300, 0.02                                    # s

a, x, p, ROWS = A0, 0.0, 0.0, []
for i in range(int(END / DT) + 1):
    if i % 100 == 0:
        ROWS.append((i * DT, a, CAT0 - x, x, p))
    # the rule of the middle point
    r1, r2 = K1 * a * (CAT0 - x), K2 * x
    am, xm = a - DT / 2 * r1, x + DT / 2 * (r1 - r2)
    r1, r2 = K1 * am * (CAT0 - xm), K2 * xm
    a, x, p = a - DT * r1, x + DT * (r1 - r2), p + DT * r2
assert all(abs(r[1] + r[3] + r[4] - A0) < 1e-9 for r in ROWS)          # no A is lost
assert ROWS[-1][2] > 0.99 * CAT0 and ROWS[-1][4] > 0.99 * A0           # the catalyst is back, the product is there
TOP = max(ROWS, key=lambda r: r[3])
assert 5 < TOP[0] < 60 and round(TOP[3], 2) == 0.11, TOP


@figure("p2-07-catalyst-or-intermediate", size=(FULL, 2.6), panels=2, aspect="auto", kind="graph",
        alt="Two graphs against time over 300 seconds. Left: A falls from 1.0 to zero and the product rises from zero to 1.0. Right: "
            "the catalyst starts at 0.20, dips to 0.09 and comes back to 0.20. The intermediate X starts at zero, rises to 0.11 and "
            "goes back to zero.")
def catalyst_or_intermediate(left, right):
    pl.plot_frame(left, 0, END, 0, 1.05, x="t", y="c", xunit="s", yunit="mmol/L", xticks=(0, 100, 200, 300), yticks=(0, 0.5, 1))
    pl.plot_frame(right, 0, END, 0, 0.25, x="t", y="c", xunit="s", yunit="mmol/L", xticks=(0, 100, 200, 300),
                  yticks=(0, 0.1, 0.2))
    left.curve([(r[0], r[1]) for r in ROWS], color=PEROXIDE, width=1.5)
    left.curve([(r[0], r[4]) for r in ROWS], color=RED, width=1.5, dash="dashed")
    left.text((12, 0.93), "A", pos="right", color=PEROXIDE)
    left.text((150, 0.80), "product", pos="right", color=RED)
    right.curve([(r[0], r[2]) for r in ROWS], color=MARK, width=1.5)
    right.curve([(r[0], r[3]) for r in ROWS], color=RED, width=1.5, dash="dotted")
    right.text((120, 0.205), "the catalyst", pos="above", color=MARK, gap=2)
    right.text((120, 0.048), "the intermediate X", pos="above right", color=RED, gap=0)
    left.caption, right.caption = "what the equation names", "what it does not name"
