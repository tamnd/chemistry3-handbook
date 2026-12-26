"""B1, Chapter 7, fig:enz-problem-apple-data. The colour of five slices in an hour. Invented for this page."""

from _b1_07 import graph
from _b1 import STRUT, page
from chb.figlib import FULL, figure

MINUTES = range(0, 61, 10)
COLOUR = {"A": (0, 3, 5, 6.2, 7, 7.5, 7.8), "B": (0, 0.3, 0.5, 0.6, 0.7, 0.8, 0.9), "C": (0, 1.5, 2.6, 3.4, 4.0, 4.4, 4.7),
          "D": (0, 2.6, 4.5, 5.7, 6.5, 7.1, 7.4), "E": (0, 4.2, 6.3, 7.3, 7.9, 8.2, 8.4)}
INK = {"A": "#374151", "B": "#4D7C0F", "C": "#1D4ED8", "D": "#B45309", "E": "#BE123C"}


@figure("b1-07-problem-apple-data", size=(0.95 * FULL, 2.9), kind="graph",
        alt="The colour of five slices, from 0 for white to 10 for dark brown, every ten minutes for an hour. At the end E is at 8.4, A at 7.8, D at 7.4, C "
            "at 4.7 and B at 0.9. After ten minutes E is at 4.2, A at 3.0, D at 2.6, C at 1.5 and B at 0.3.")
def draw(c):
    page(c, 0.95 * FULL, 2.9)
    at = graph(c, 1.2, 1.35, 10.6, 5.25, (0, 60), (0, 10), MINUTES, range(0, 11, 2), "time in minutes", "colour, from 0 for white to 10 for dark brown")
    for name, values in COLOUR.items():
        pts = [at(t, v) for t, v in zip(MINUTES, values)]
        c.path(pts, color=INK[name], width=1.6)
        for p in pts:
            c.circle(p, 0.07, fill=INK[name], color=None)
        dy = {"E": 0.1, "A": 0.05, "D": -0.12}.get(name, 0.0)
        c.text((pts[-1][0], pts[-1][1] + dy), STRUT + name, pos="right", color=INK[name], gap=5)
