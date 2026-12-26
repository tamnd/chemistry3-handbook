"""P6, Chapter 12, fig:ups-slow-fast. The mean work of one lift that is cut into more and more strokes."""

from _p6_12 import D_A, ENERGY, FACTOR, FILL, FULL, SMALL, graph, lift, page, rect, words

from chb.figlib import figure


@figure("p6-12-slow-and-fast-lift", size=(FULL, 2.7), kind="graph",
        alt="The mean work in kT for 1, 2, 4, 10 and 100 strokes: 0.269, 0.226, 0.206, 0.194 and 0.187. The bars come down to the "
        "line of the free energy at 0.186. The part above the line is waste.")
def f(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.5, 1.35, 10.0, 5.9), (0.4, 5.6), (0, 0.32), range(1, 6), (0, 0.1, 0.2, 0.3), "strokes, with a rest after each",
              "mean work in $kT$",
              xticklabels=["1", "2", "4", "10", "100"])
    for i, n in enumerate((1, 2, 4, 10, 100)):
        w = lift(n)
        (x0, y0), (x1, y1) = g(i + 0.7, 0), g(i + 1.3, w)
        ym = g(0, D_A)[1]
        rect(c, x0, y0, x1, ym, color=FACTOR, fill=FACTOR, k=0.75, width=0.7, layer=FILL)
        rect(c, x0, ym, x1, y1, color=ENERGY, fill=ENERGY, k=0.45, width=0.7, layer=FILL)
        words(c, (x0 + x1) / 2, y1 + 0.25, f"{w:.3f}", size=SMALL)
    c.segment(g(0.4, D_A), g(5.6, D_A), color=FACTOR, width=1.8)
    words(c, 10.2, g(0, D_A)[1], "$\\Delta A = 0.186\\,kT$", pos="right", color=FACTOR)
    words(c, 10.2, g(0, D_A)[1] + 0.7, "above it: waste", pos="right", size=SMALL, color=ENERGY)
