"""O1, Chapter 2, fig:drw-problem-curves. A problem: three families without names, and one point at a wrong height."""

from _o1_02 import Graph, boiling, page
from chb.figlib import FULL, figure

H = 2.9
B = boiling()
FIRST = {"alkane": 2.016, "alcohol": 18.015, "acid": 31.99}        # the mass without a CH2; the acids start at HCOOH - CH2
CH2 = 14.027
WRONG_ONE = ("alcohol", 5, -20)
SETS = (("P", "alcohol", range(1, 8), "#0F6868"), ("Q", "acid", range(1, 7), "#B45309"), ("R", "alkane", range(3, 10), "#7C3AED"))


def points(kind, some):
    """(molar mass, °C), with one point moved."""
    return [(FIRST[kind] + n * CH2, B[kind][n] + (WRONG_ONE[2] if (kind, n) == WRONG_ONE[:2] else 0)) for n in some]


@figure("o1-02-problem-curves", size=(FULL, H), aspect="auto", kind="graph",
        alt="Boiling point against molar mass for three families P, Q and R. Q lies highest, P in the middle and R lowest. One point of P, near 88 "
            "grams per mole, lies under the line of its neighbours.")
def problem_curves(c):
    page(c, FULL, H)
    assert abs(points("acid", [1])[0][0] - 46.02) < 0.02 and abs(points("alcohol", [5])[0][0] - 88.15) < 0.02
    g = Graph(c, 1.6, 1.1, 9.8, 5.5, (25, 135), (-60, 220)).ticks(range(40, 131, 20), range(-50, 201, 50), "molar mass in g/mol", "boiling point in °C")
    for name, kind, some, colour in SETS:
        g.dots(points(kind, some), colour, 0.1)
        x, y = points(kind, some)[-1]
        c.text(g.at(x + 2, y), rf"\textbf{{{name}}}", pos="right", color=colour, gap=1)
