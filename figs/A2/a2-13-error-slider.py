"""A2, Chapter 13, fig:wrg-slider. The odds of A against B on a scale of powers of ten, for errors from 1.5 to 10 ppm."""

from _a2_13 import A, FULL, GREY, STRUT, S_A, S_B, Graph, figure, math, page


@figure("a2-13-error-slider", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A falling curve. Across stands the error from 1.5 to 10 ppm, up the odds of A against B in powers of ten, from 1 to "
            "ten thousand million. Three stops are marked: 1.6 million to 1 at 2 ppm, 35 to 1 at 4 ppm and 2.4 to 1 at 8 ppm.")
def error_slider(c):
    page(c, FULL, 2.9)
    g = Graph(c, (2.2, 12.9, 1.3, 6.45), (1, 10), (0, 10), range(1, 11), (0, 2, 4, 6, 8, 10), "error of a computed shift, in ppm", "odds of A against B",
              ynames=("1 to 1", "$10^2$ to 1", "$10^4$ to 1", "$10^6$ to 1", "$10^8$ to 1", "$10^{10}$ to 1"))
    f = lambda s: (S_B - S_A) / (2 * s * s) / math.log(10)
    g.line(f, A, 2.0, xs=(1.58, 10))
    for s, words, dx, dy in ((2, "1.6 million to 1", 0.25, 0.25), (4, "35 to 1", 0.1, 0.4), (8, "2.4 to 1", 0.0, 0.42)):
        c.segment(g.p(s, 0), g.p(s, f(s)), color=GREY, width=0.8, dash="dashed")
        c.circle(g.p(s, f(s)), 0.11, color=A, fill="white", width=1.8)
        c.text((g.x(s) + dx, g.y(f(s)) + dy), STRUT + words, pos="right" if s < 8 else "center", gap=0)
