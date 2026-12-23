"""Q1, Chapter 1, fig:col-square-law. The price of a room against one over the square of its size is a straight line."""

from _q1 import KINETIC, page
from _q1_01 import A, graph, price

from chb.figlib import WIDE, figure

ROOMS = (200, 100, 70, 60, 50)
assert round(price(50), 1) == 15.2 and round(price(100), 2) == 3.81


@figure("q1-01-cost-grows-as-the-square", size=(WIDE, 2.6), kind="graph", aspect="auto",
        alt="A graph of the energy of motion in electronvolts against one over the square of the size of the room. Five points for "
            "rooms of 200, 100, 70, 60 and 50 picometres lie on a straight line through zero. The last one is at 15.2 "
            "electronvolts.")
def square_law(c):
    page(c, WIDE, 2.6)
    f = graph(c, (0, 4.5), (0, 18), (1.0, 1.25, 10.0, 5.6), (0, 1, 2, 3, 4), (0, 5, 10, 15),
              "$1/r^2$ in units of $10^{-4}$ pm$^{-2}$", "energy of motion in eV")
    c.segment(f(0, 0), f(4.5, 4.5e-4 * A), color=KINETIC, width=1.5)
    for r in ROOMS:
        q = f(1e4 / r ** 2, price(r))
        c.points([q], color="ink", r=2.6)
        c.text(q, f"{r} pm", pos="above" if r == 200 else "below right", gap=7 if r == 200 else 4, size="footnotesize")
