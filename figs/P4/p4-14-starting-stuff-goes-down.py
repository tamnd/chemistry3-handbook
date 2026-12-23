"""P4, Chapter 14, fig:osc-fuel. The same closed vessel: the fuel A at the ten peaks of X."""

from _p4_14 import FULL, HIDDEN, USED, closed, column, frame, page, trace

from chb.figlib import figure

RUN = closed(120)
X = column(RUN, 2)
TOPS = [RUN[i] for i in range(1, len(RUN) - 1) if X[i - 1] < X[i] >= X[i + 1]]
assert [f"{r[1]:.2f}" for r in TOPS] == ["0.95", "0.83", "0.73", "0.63", "0.54", "0.46", "0.38", "0.32", "0.26", "0.20"]


@figure("p4-14-starting-stuff-goes-down", size=(FULL, 2.3), kind="graph",
        alt="The amount of the fuel A against the time falls from 0.96 to 0.19 and never rises. Ten marks on the curve show the peaks of the hidden "
            "substance X. The curve is a little steeper at each mark, like a stair with worn steps.")
def fuel(c):
    page(c, FULL, 2.3)
    f = frame(c, (0, 120), (0, 1), (1.4, 1.0, 12.6, 5.0))
    f.axes("t", "", "1/k_1", "", xticks=(0, 20, 40, 60, 80, 100, 120), yticks=(0, 0.5, 1), over=0.2)
    c.text(f(100, 0.42), "fuel A", pos="center", color=USED)
    trace(c, f, column(RUN, 0), column(RUN, 1), color=USED, width=1.6)
    for i, r in enumerate(TOPS):
        q = f(r[0], r[1])
        c.segment((q[0], q[1] - 0.28), (q[0], q[1] + 0.28), color=HIDDEN, width=1.2)
        c.text((q[0], q[1] + 0.5), str(i + 1), pos="center", color=HIDDEN)
