"""Q1, Chapter 3, fig:ope-check-own-function. Three functions and what an operator makes of them: twice the function, another shape, minus the function."""

from _q1_03 import INK, MINUS, PLUS, W95, graph, line, math, page, text

from chb.figlib import figure

H = 1.85
BELL = lambda u: math.exp(-((u - 0.5) / 0.16) ** 2)
CASES = ((lambda u: 0.75 * math.sin(math.pi * u), lambda u: 1.5 * math.sin(math.pi * u)),
         (lambda u: 1.2 * BELL(u), lambda u: -1.05 * (u - 0.5) / 0.16 * BELL(u) * 2),
         (lambda u: 1.1 * math.sin(2 * math.pi * u), lambda u: -1.1 * math.sin(2 * math.pi * u)))


@figure("q1-03-check-own-function", size=(W95, H), kind="graph",
        alt="Three graphs, each with a full and a dashed line. In the first the dashed line is a hill of the same shape as the full one and twice as high. In the second the full line is one hill, and the dashed line is a hill "
            "followed by a valley. In the third the dashed line is the full one turned upside down.")
def three(c):
    page(c, W95, H)
    for i, (f, g) in enumerate(CASES):
        x0 = 0.3 + 4.3 * i
        x1, base = x0 + 3.6, (1.35, 2.25, 2.25)[i]
        line(c, x0, x1, base)
        c.path(graph(f, x0, x1, base, 1.0 if i else 1.55), color=PLUS, width=1.8)
        c.path(graph(g, x0, x1, base, 1.0 if i else 1.55), color=MINUS, width=1.8, dash="dashed")
        text(c, (x0 + x1) / 2, 4.3, str(i + 1), INK, size="normalsize")
    text(c, 6.4, 0.3, "full: in\\qquad dashed: out", INK)
