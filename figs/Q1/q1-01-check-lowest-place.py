"""Q1, Chapter 1, fig:col-check-lowest. The sum of two costs for He+, which the reader does not get told."""

from _q1 import TOTAL, page
from _q1_01 import A0, RY, graph, total

from chb.figlib import WIDE, figure

assert round(A0 / 2) == 26 and round(4 * RY) == 54


@figure("q1-01-check-lowest-place", size=(WIDE, 2.7), kind="graph", aspect="auto",
        alt="A curve of the sum in electronvolts against r in picometres. It comes down steeply, has its lowest place a little beyond "
            "25 picometres and below minus 50 electronvolts, and rises slowly.")
def lowest(c):
    page(c, WIDE, 2.7)
    f = graph(c, (0, 125), (-60, 20), (1.3, 1.25, 10.3, 5.9), (0, 25, 50, 75, 100, 125), (-60, -40, -20, 0, 20), "$r$ in pm", "sum in eV", zero=True)
    lo = next(r / 100 for r in range(800, 3000) if total(r / 100, z=2) < 20)
    f.curve(lambda r: total(r, z=2), lo, 125, color=TOTAL, width=2.0)
