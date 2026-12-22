"""F3, Chapter 4, fig:tru-problem-eight-in-a-row. Two rings weighed in turn on a balance that drifts, for a problem."""

from _f3_04 import LATER, READ, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SHOWN = [12.500, 12.545, 12.511, 12.554, 12.519, 12.566, 12.531, 12.576]
A, B = SHOWN[::2], SHOWN[1::2]
assert abs(mean(B) - mean(A) - 0.045) < 1e-9
_d = [B[k] - (A[k] + A[k + 1]) / 2 for k in range(3)]
assert [round(v, 4) for v in _d] == [0.0395, 0.0390, 0.0410] and abs(mean(_d) - 0.0398) < 0.0001


@figure("f3-04-problem-eight-in-a-row", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Eight points in the order of the weighings. The four points of ring A climb from 12.500 to 12.531 grams, and the "
            "four points of ring B between and after them climb from 12.545 to 12.576 grams.")
def problem_eight_in_a_row(c):
    f = ph.Frame(c, (0.4, 8.6), (12.49, 12.585))
    ticks = [12.50, 12.52, 12.54, 12.56, 12.58]
    f.axes("", "", over=(0, 0), xticks=range(1, 9), yticks=ticks, yticklabels=[f"{t:.2f}" for t in ticks])
    c.text(f(4.5, 12.4735), "number of the weighing", pos="center")
    c.text(f(0.4, 12.592), "display, g", pos="right", gap=0)
    for k, v in enumerate(SHOWN):
        a = k % 2 == 0
        c.point(f(k + 1, v), color=READ if a else LATER, r=2.9)
        c.text(f(k + 1, v), "A" if a else "B", pos="above", gap=4, color=READ if a else LATER)
