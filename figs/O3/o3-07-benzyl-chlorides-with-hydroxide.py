"""O3, Chapter 7, fig:ham-benzyl-hydroxide. The same seven chlorides with hydroxide at 30 °C: the points make a U."""

from _o3_07 import BENZYL, FULL, META, PARA, POINT, RATE_NAME, SIGMA_NAME, dot, figure, graph, name, page, relative

ROWS = relative(BENZYL, 2)


@figure("o3-07-benzyl-chlorides-with-hydroxide", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A graph against sigma for seven benzyl chlorides with hydroxide. Para CH3 stands high at the left, at 0.27. The points fall to "
            "meta Br, the lowest, at 0.39 and minus 0.27, and rise again to para CN at 0.62 and 0.14. They lie on no straight line.")
def benzyl_hydroxide(c):
    page(c, FULL, 2.85)
    f = graph(c, (1.5, 1.1, 13.0, 6.4), (-0.3, 0.75), (-0.4, 0.4), SIGMA_NAME, RATE_NAME, [-0.2, 0, 0.2, 0.4, 0.6], [-0.4, -0.2, 0, 0.2, 0.4])
    where = {("m", "CH3"): "below left", ("m", "Br"): "below right"}
    for p, g, s, v in ROWS:
        dot(c, f, s, v, name(p, g), where.get((p, g), "right"), PARA if p == "p" else META if p else POINT, gap=6, r=0.1)
