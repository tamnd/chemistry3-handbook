"""A2, Chapter 13, fig:wrg-list-slider. The chance for suspect A against the trust in the list, for programs that say 99, 90 and 60 percent."""

from _a2_13 import A, B, C, FULL, STRUT, Graph, figure, num, page


@figure("a2-13-list-slider", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three straight lines from the corner. Across stands the trust that the right one is on the list, from 0 to 100 percent, up "
            "the chance for suspect A. The lines end at 99, 90 and 60 percent. At a trust of 80 percent they have reached 79, 72 and "
            "48. A dashed line stands at 95 percent.")
def list_slider(c):
    page(c, FULL, 2.7)
    g = Graph(c, (1.6, 10.2, 1.3, 6.1), (0, 100), (0, 100), range(0, 101, 20), range(0, 101, 20), r"trust that the right one is on the list, in \%", r"chance for A, in \%")
    c.segment(g.p(0, 95), g.p(100, 95), color="ink", width=0.8, dash="dashed")
    for p, ink, dash in ((99, A, "solid"), (90, B, "solid"), (60, C, "solid")):
        g.line(lambda t, p=p: t * p / 100, ink, 2.0, n=2, dash=dash)
        c.text((10.35, g.y(p) - (0.12 if p == 90 else -0.12 if p == 99 else 0)), STRUT + rf"program says {p}\,\%", pos="right", gap=0, color=ink)
        c.circle(g.p(80, 0.8 * p), 0.1, color=ink, fill="white", width=1.8)
        c.text((g.x(80) + (0.2 if p == 60 else -0.2), g.y(0.8 * p) + (-0.28 if p == 60 else 0.22)), num(0.8 * p, 0), pos="right" if p == 60 else "left", gap=0, color=ink)
