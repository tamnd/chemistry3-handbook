"""Q1, Chapter 1, fig:col-problem-iron. The energy that frees the last electron, against the square of the charge, and the rest.

The six energies are those of the NIST Atomic Spectra Database (kramida2024), computed there with the complete theory.
"""

from _q1 import GREY, KINETIC, page
from _q1_01 import RY, graph

from chb.figlib import WIDE, figure

LAST = {1: 13.598, 8: 871.41, 12: 1962.66, 16: 3494.19, 20: 5469.86, 26: 9277.69}      # eV
REST = {z: e - RY * z * z for z, e in LAST.items()}
assert round(REST[26]) == 80 and round(100 * REST[26] / (676 * RY), 1) == 0.9


@figure("q1-01-problem-iron-with-one-electron", size=(WIDE, 3.6), kind="graph", aspect="auto",
        alt="Two graphs against the square of the charge from 0 to 700. Above, six points up to 9278 electronvolts lie on a line "
            "through zero. Below, the difference between the points and the line grows from zero to 80 electronvolts at iron, "
            "faster and faster.")
def iron(c):
    page(c, WIDE, 3.6)
    f = graph(c, (0, 700), (0, 10000), (1.5, 5.3, 10.3, 8.2), (0, 200, 400, 600), (), "", "energy in eV")
    f.axes("", "", xticks=(), yticks=(0, 5000, 10000), yticklabels=["0", "5{,}000", "10{,}000"], grid=True)
    c.segment(f(0, 0), f(700, 700 * RY), color=GREY, width=1.3)
    c.points([f(z * z, e) for z, e in LAST.items()], color="ink", r=2.6)
    c.text(f(676, LAST[26]), "iron", pos="above left", gap=4, size="footnotesize")
    c.text(f(330, 4000), "the law", pos="below right", gap=3, size="footnotesize", color=GREY)
    g = graph(c, (0, 700), (0, 100), (1.5, 1.25, 10.3, 3.9), (0, 200, 400, 600), (0, 50, 100), "$Z^2$", "point minus line, in eV")
    c.points([g(z * z, REST[z]) for z in LAST], color=KINETIC, r=2.6)
