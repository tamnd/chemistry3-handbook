"""M1, Chapter 11, fig:tac-melting. Melting points against the share of pieces of five units that are not all on one side, from Barranco-Garcia and others 2023, Xu and others 2019 and Wang and others 2023."""

from _m1_11 import ONE, OTHERS, THREE, TRIADS, TWO, WRONG, graph, lines, mark, page, says
from chb.figlib import FULL, figure


@figure("m1-11-melting-against-errors", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A graph with the share of broken pieces of five to the right and the melting point upwards. Five full points lie near 136 degrees, four squares near 148, three triangles between 163 and 168, and three open points at 152, 163 and 163.")
def melting_against_errors(c):
    page(c, FULL, 3.3)
    f = graph(c, (0, 25), (130, 170), (1.6, 1.6, 8.9, 7.3), [0, 5, 10, 15, 20, 25], [130, 140, 150, 160, 170], "pieces of five with an error (percent)", "melting point (°C)")
    look = {"L": ("circle", ONE), "H": ("square", THREE)}
    for r in TRIADS:
        mark(c, f(100 - r["mmmm"], r["melting"]), *look[r["family"]])
    for r in OTHERS:
        if r["mmmm"]:
            mark(c, f(100 - r["mmmm"], r["melting"]), "open" if r["paper"] == "xu2019" else "triangle", TWO if r["paper"] == "xu2019" else WRONG)
    for y, kind, colour, rows_ in ((6.9, "triangle", WRONG, ("one paper of 2023,", "solid catalysts")), (5.4, "open", TWO, ("a paper of 2019,", "three catalysts")), (3.9, "square", THREE, ("another paper of 2023,", "catalyst H")), (2.4, "circle", ONE, ("the same paper,", "catalyst L"))):
        mark(c, (9.7, y - 0.2), kind, colour)
        lines(c, 10.05, y, rows_, pos="right")
    says(c, 0.2, 0.3, "measured", pos="right")
