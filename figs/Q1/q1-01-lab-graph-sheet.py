"""Q1, Chapter 1, fig:col-lab-sheet. The sheet for hydrogen with squares of one centimetre, and two points of each curve."""

from _q1 import KINETIC, POTENTIAL, page
from _q1_01 import graph, price, pull

from chb.figlib import WIDE, figure

assert round(price(30), 1) == 42.3 and round(pull(30), 1) == -48.0 and round(price(40), 1) == 23.8 and round(pull(40), 1) == -36.0


@figure("q1-01-lab-graph-sheet", size=(WIDE, 3.3), kind="graph", aspect="auto",
        alt="A sheet of squares with r from 0 to 200 picometres and the energy from minus 50 to 50 electronvolts. Two red points mark "
            "the price at 30 and 40 picometres, 42 and 24 electronvolts. Two green ones mark the pull at the same places, minus 48 "
            "and minus 36.")
def sheet(c):
    page(c, WIDE, 3.3)
    f = graph(c, (0, 200), (-50, 50), (1.3, 1.25, 10.3, 7.3), tuple(range(0, 201, 20)), tuple(range(-50, 51, 10)), "$r$ in pm", "energy in eV", zero=True)
    for r in (30, 40):
        c.points([f(r, price(r))], color=KINETIC, r=2.8)
        c.points([f(r, pull(r))], color=POTENTIAL, r=2.8)
    c.text(f(44, 34), "price", pos="right", gap=4, color=KINETIC)
    c.text(f(44, -38), "pull", pos="right", gap=4, color=POTENTIAL)
