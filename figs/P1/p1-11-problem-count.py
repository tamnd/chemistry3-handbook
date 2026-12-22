"""P1, Chapter 11, fig:sha-problem-count. Three ways to place six atoms round one, with numbers, for a problem."""

from _p1_11f import HEXAGON, OCTAHEDRON, PRISM

from chb.figlib import FULL, domains, figure


@figure("p1-11-problem-count", size=(FULL, 2.15), panels=3, share=False, kind="molecule-3d",
        alt="Three models with an atom A and six numbered places round it: (a) an octahedron, (b) a prism with a triangle above "
            "and the same triangle below, (c) a flat hexagon.")
def problem_count(a, b, c):
    for canvas, places, view, name in ((a, OCTAHEDRON, (40, 24), "octahedron"), (b, PRISM, (84, 8), "prism"),
                                       (c, HEXAGON, (12, 52), "flat hexagon")):
        domains.groups(canvas, 6, places=places, ends=list("123456"), turn=view[0], tilt=view[1], scale=0.85)
        canvas.caption = name
