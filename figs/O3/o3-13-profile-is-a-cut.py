"""O3, Chapter 13: profile is a cut."""

from _o3_13 import GREY, STEPS, Graph, Land, lowest_way, model, page, road, words
from chb.figlib import FULL, figure


@figure("o3-13-profile-is-a-cut", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Left: the map with a line that runs through one valley, over the pass and into the other valley. Right: a curve of "
            "the energy along this line, with a level start, a hill of 33 kJ/mol and a level end.")
def profile_is_a_cut(c):
    page(c, FULL, 2.45)
    m = Land(c, road, (0.95, 3.2), (0.95, 3.2), (0.75, 0.9, 4.75, 4.75), STEPS)
    w = [q for q in lowest_way() if q[1] < 3.0 and q[2] < 3.0]
    m.way([(q[1], q[2]) for q in w], colour="#111827", width=1.8)
    m.cross(1.389, 1.389)
    words(c, 3.1, 0.5, "distance A to B")
    words(c, 0.75, 6.0, "distance B to C", pos="right")
    g = Graph(c, (-1.9, 1.9), (-5, 45), (7.9, 1.25, 5.1, 4.2), (), [(0, "0"), (20, "20"), (40, "40")], "way along the line, pulled straight", "energy in kJ/mol")
    c.path([g(q[0], q[3]) for q in w if abs(q[0]) < 1.85], color="#111827", width=1.8)
    c.arrow((5.7, 3.2), (6.75, 3.2), color=GREY, width=1.6)
    words(c, g(0, 33)[0], g(0, 38.5)[1], "pass, 33")
    model(c, 13.2, 5.75)
