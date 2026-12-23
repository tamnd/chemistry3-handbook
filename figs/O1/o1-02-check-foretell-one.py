"""O1, Chapter 2, fig:drw-foretell-one. A check question: one member of a family is missing in the graph."""

from _o1_02 import FAMILY, STRUT, Graph, boiling, page
from chb.figlib import FULL, figure

H = 2.35
A = boiling()["acid"]


@figure("o1-02-check-foretell-one", size=(FULL, H), aspect="auto", kind="graph",
        alt="Boiling points of acids with 1 to 6 carbon atoms: 101, 118, 141, a gap with a question mark at 4, 186 and 204 degrees Celsius.")
def check_foretell_one(c):
    page(c, FULL, H)
    g = Graph(c, 2.4, 1.1, 8.6, 4.1, (0.5, 6.5), (90, 215)).ticks(range(1, 7), (100, 120, 140, 160, 180, 200), "carbon atoms in the acid", "boiling point in °C")
    for n, t in A.items():
        if n == 4:
            p = g.at(4, 90)
            c.segment(p, (p[0], p[1] + 4.0), color=FAMILY["acid"], width=0.8, dash="dashed")
            c.text((p[0], p[1] + 2.3), STRUT + r"\textbf{?}", color=FAMILY["acid"], pos="right")
        else:
            g.dots([(n, t)], FAMILY["acid"], 0.11)
            c.text(g.at(n, t), STRUT + f"{t:.1f}", pos="above", size="small")
