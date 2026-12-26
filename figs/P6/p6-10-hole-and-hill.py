"""P6, Chapter 10, fig:vir-hole-hill. The curve f(r) r r of argon at 300 K with its two areas."""

from _p6_10 import FACTOR, FULL, GREY, areas, graph, hole_and_hill, page, words

from chb.figlib import figure


@figure("p6-10-hole-and-hill", size=(FULL, 3.1), kind="graph",
        alt="A curve against the distance from zero to one nanometre. It falls to minus 0.092 at 0.31 nanometres, comes up "
            "steeply, crosses zero at 0.349 and has its peak of 0.076 at 0.40 nanometres, then it falls slowly. The grey hole "
            "under the line has 46.0 cubic centimetres per mole, and the coloured hill over it has 61.6.")
def fig(c):
    page(c, FULL, 3.1)
    f = graph(c, (1.7, 1.3, 12.9, 6.5), (0, 1.0), (-0.11, 0.09), (0, 0.2, 0.4, 0.6, 0.8, 1.0), (-0.1, -0.05, 0, 0.05), "distance $r$ / nm", "$f(r)\\,r^2$ / nm²")
    hole_and_hill(c, f, 300, 1.0)
    hole, hill = areas(300)
    words(c, f(0.36, 0)[0], f(0, -0.055)[1], "hole", pos="right", color=GREY)
    words(c, f(0.36, 0)[0], f(0, -0.055)[1] - 0.45, f"{hole:.1f} cm³/mol", pos="right", color=GREY)
    words(c, f(0.52, 0)[0], f(0, 0.055)[1], f"hill: {hill:.1f} cm³/mol", pos="right", color=FACTOR)
    words(c, f(0.6, 0)[0], f(0, -0.075)[1], f"$B$ = {hole:.1f} − {hill:.1f} = −{hill - hole:.1f} cm³/mol", pos="right")
