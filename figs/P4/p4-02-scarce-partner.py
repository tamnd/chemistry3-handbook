"""P4, Chapter 2, fig:fad-scarce-partner. The scarce partner with 1, 1.5, 3 and 100 times as much of the other."""

from _p4_02 import BACK, FORWARD, FULL, HIDDEN, USED, frame, page, scarce

from chb.figlib import figure

ROWS = ((1, "1", FORWARD, "solid"), (1.5, "1.5", BACK, "dashed"), (3, "3", HIDDEN, "dash dot"), (100, "100", USED, "solid"))


@figure("p4-02-scarce-partner", size=(FULL, 2.4), kind="graph",
        alt="Four curves of A from 1, against the time from 0 to 6. They begin with one slope. At 6 the curve with equal amounts is at 0.14, with 1.5 times "
            "as much B at 0.05, with 3 times at 0.01, and with 100 times at 0.003. On the right the same curves on an axis of logarithms fan out.")
def scarce_ones(c):
    page(c, FULL, 2.4)
    import math
    f = frame(c, (0, 6), (0, 1), (1.0, 0.9, 5.9, 5.45))
    f.axes("k[\\mathrm{B}]_0t", "[\\mathrm{A}]/[\\mathrm{A}]_0", xticks=range(0, 7), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.15)
    g = frame(c, (0, 6), (-3, 0), (8.6, 0.9, 12.3, 5.45))
    g.axes("", "[\\mathrm{A}]/[\\mathrm{A}]_0", xticks=(0, 2, 4, 6), yticks=range(-3, 1), yticklabels=["0.001", "0.01", "0.1", "1"], over=0.15)
    for m, name, col, dash in ROWS:
        f.curve(lambda t, m=m: scarce(m, t), 0, 6, color=col, width=1.5, dash=dash)
        g.curve(lambda t, m=m: math.log10(scarce(m, t)), 0, 6, color=col, width=1.5, dash=dash)
        c.text(g(6, math.log10(scarce(m, 6))), name, pos="right", gap=4, tick=True, color=col)
    assert [round(scarce(m, 6), 3) for m, *_ in ROWS] == [0.143, 0.050, 0.012, 0.003]
