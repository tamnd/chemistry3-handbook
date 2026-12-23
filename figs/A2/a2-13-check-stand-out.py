"""A2, Chapter 13, fig:wrg-stand-out. Three suspects with ten deviations each: many small ones, one large one, all too high."""

from _a2_13 import C, FULL, STRUT, Graph, figure, page


@figure("a2-13-check-stand-out", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Three panels P, Q and R with ten bars each and the mean of the sizes. P has bars between minus 2.1 and 2.2, mean 1.50. "
            "Q has nine bars shorter than 1 and one of minus 9.6 at carbon atom 6, mean 1.50. R has ten bars between 2.8 and 3.6, "
            "all upward, mean 3.20.")
def check_stand_out(c):
    page(c, FULL, 2.45)
    rows = (("P", (1.8, -1.2, 1.5, -2.1, 0.9, -1.7, 2.2, -1.1, 1.4, -1.1)), ("Q", (0.6, -0.5, 0.8, -0.4, 0.7, -9.6, 0.5, -0.9, 0.3, -0.7)),
            ("R", (3.4, 2.9, 3.6, 3.1, 3.3, 2.8, 3.5, 3.0, 3.2, 3.2)))
    for j, (name, dev) in enumerate(rows):
        x0 = 0.9 + 4.4 * j
        g = Graph(c, (x0, x0 + 3.6, 0.95, 5.2), (0.3, 10.7), (-10, 10), (1, 3, 5, 7, 9), (-10, -5, 0, 5, 10), foot=0)
        for k, d in enumerate(dev):
            g.bar(k + 1, d, C, 0.2)
        c.text((x0 + 1.8, 5.75), STRUT + rf"\textbf{{{name}}}: mean {sum(abs(d) for d in dev) / 10:.2f} ppm")
    c.text((6.73, 0.2), STRUT + "number of the carbon atom (up: computed too high, in ppm)")
