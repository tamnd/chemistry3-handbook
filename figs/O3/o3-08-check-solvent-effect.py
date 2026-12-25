"""O3, Chapter 8, fig:kie-check-solvent. Three model plots of the rate against the share of heavy water, with letters."""

from _o3_08 import FULL, GREY, POINT, by_parts, dot, figure, graph, letter, model, page
SHIFT = [(0.01, -0.012, 0.008, 0.011, -0.006), (-0.008, 0.006, -0.01, 0.004, 0.003), (0.006, 0.002, -0.004, -0.007, 0.005)]


@figure("o3-08-check-solvent-effect", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three plots of the rate against the share of heavy water, each with five points and their errors and a straight dotted line between the "
            "ends. A: the points lie on the line. B: the middle ones lie under it. C: they lie a bit further under it.")
def check_solvent(c):
    page(c, FULL, 2.2)
    for k, t in enumerate("ABC"):
        x = 0.85 + 4.45 * k
        f = graph(c, (x, 1.05, x + 3.45, 4.7), (0, 1), (0.2, 1.1), "share $n$" if k == 1 else "", "$k_n/k_0$" if k == 0 else "", [0, 0.5, 1],
                  [0.2, 0.6, 1.0], xl=["$0$", "$0.5$", "$1$"], yl=["$0.2$", "$0.6$", "$1.0$"])
        c.segment(tuple(f(0, 1)), tuple(f(1, 1 / 2.97)), color=GREY, width=1.0, dash="dotted")
        for n, d in zip((0, 0.25, 0.5, 0.75, 1), SHIFT[k], strict=True):
            v = by_parts(n, k + 1) * (1 + d)
            e = 0.02 * v
            c.segment(tuple(f(n, v - e)), tuple(f(n, v + e)), color=POINT, width=1.0)
            dot(c, f, n, v, r=0.06)
        letter(c, x + 3.1, 4.35, t)
    model(c, 13.2, 5.2)
