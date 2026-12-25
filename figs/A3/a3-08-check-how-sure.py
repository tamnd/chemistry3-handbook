"""A3, Chapter 8, fig:ppr-check-sure. Three rows of standards with a scatter of 0.40, 0.04 and 0.004 units."""

from _a3_08 import FIRST, GREY, WRONG, line_of, model, page, plot, spot, words

from chb.figlib import FULL, figure

H = 3.2
OFF = (1, -1.6, 1.0, -0.4)


@figure("a3-08-check-how-sure", size=(FULL, H), kind="graph",
        alt="Three small graphs of signal against amount, each with four standards and a line, and a dashed way from the signal of the unknown to the amount 5. In "
            "graph A the points lie far from the line, in graph B close to it, and in graph C on it.")
def sure(c):
    page(c, FULL, H)
    for k, (name, s) in enumerate((("A", 0.75), ("B", 0.13), ("C", 0.0))):
        x0 = 1.0 + 4.35 * k
        f = plot(c, (x0, 1.45, x0 + 3.4, 6.4), (0, 9), (0, 9), (0, 2, 4, 6, 8), (), "amount", "signal")
        pts = [(m, m + s * o) for m, o in zip((2, 4, 6, 8), OFF, strict=True)]
        a, b = line_of(pts)
        c.segment(spot(f, 0.5, a + 0.5 * b), spot(f, 8.8, a + 8.8 * b), color=GREY, width=1.2)
        for q in pts:
            c.circle(spot(f, *q), 0.11, fill=FIRST, color=FIRST, width=0.5)
        z = a + 5 * b
        c.segment(spot(f, 0, z), spot(f, 5, z), color=WRONG, width=1.2, dash="dashed")
        c.arrow(spot(f, 5, z), spot(f, 5, 0.1), color=WRONG, width=1.2, dash="dashed")
        words(c, x0 + 0.35, 6.1, name)
    model(c, 13.3, 7.75)
