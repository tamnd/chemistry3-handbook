"""P4, Chapter 2, fig:fad-problem-order-that-moves. Six rates on two axes with logarithms, and one line through all of them."""

import math

from _p4_02 import BACK, WIDE, dots, frame, np, page

from chb.figlib import figure

P, R = (20, 10, 5, 2.5, 1.25, 0.625), (5.00, 4.29, 3.33, 2.31, 1.43, 0.81)
S, B = np.polyfit(np.log10(P), np.log10(R), 1)
assert round(float(S), 2) == 0.53


@figure("p4-02-problem-order-that-moves", size=(WIDE, 2.4), kind="graph",
        alt="Six points of the rate against the pressure on axes with logarithms. They rise on a curve that gets flatter. One straight line goes through the "
            "middle of them: the points at both ends lie below it and the ones in the middle lie above it.")
def moves(c):
    page(c, WIDE, 2.4)
    lg = math.log10
    f = frame(c, (lg(0.5), lg(30)), (lg(0.6), lg(8)), (1.2, 0.9, 8.6, 5.3))
    f.axes("p", "r", "kPa", "kPa/min", xticks=[lg(v) for v in (0.5, 1, 2, 5, 10, 20)], xticklabels=["0.5", "1", "2", "5", "10", "20"],
           yticks=[lg(v) for v in (0.6, 1, 2, 4, 8)], yticklabels=["0.6", "1", "2", "4", "8"], over=0.2)
    f.curve(lambda x: float(S) * x + float(B), lg(0.5), lg(28), color=BACK, width=1.2, dash="dashed")
    dots(c, f, [lg(v) for v in P], [lg(v) for v in R], color="ink", r=2.4)
    c.text(f(lg(3.4), float(S) * lg(3.4) + float(B)), "slope 0.53", pos="below right", gap=4, color=BACK)
