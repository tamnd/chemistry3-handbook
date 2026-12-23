"""A1, Chapter 11, fig:cal-line-or-square. What is left of the load cell after a line and after a curve with a square."""

from _a1_11 import ANALYTE, RIGHT, STRUT, W, best, page, plot, pontius, rests, square

from chb.figlib import FULL, figure

X, Y = pontius()
LINE = best(X, Y)[4]
(K0, K1, K2), SQUARE = square(X, Y)
SCATTER = ((SQUARE ** 2).sum() / 37) ** 0.5
assert (round(K0, 5), round(K1, 5), round(K2, 5), round(SCATTER, 6)) == (0.00067, 0.73206, -0.00316, 0.000205)


@figure("a1-11-line-or-square", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Two plots of what is left, with the same scale from -0.005 to 0.005. After a line the points make an arch from -0.004 to 0.002 and back. After a curve with a square all points lie close to zero.")
def both(c):
    page(c, FULL, 2.35)
    for k, (head, d, ink) in enumerate((("after a line", LINE, ANALYTE), ("after a curve with a square", SQUARE, RIGHT))):
        x0 = 1.35 + k * W / 2
        f = plot(c, (x0, 1.25, x0 + 4.95, 4.85), (0, 3.1), (-0.005, 0.005), (0, 1, 2, 3), (-0.004, -0.002, 0, 0.002, 0.004), "load, million units", "",
                 yl=("$-0.004$", "$-0.002$", "0", "0.002", "0.004"))
        rests(f, X, d, ink, r=0.07, stem=False)
        c.text((x0 + 2.5, 5.45), STRUT + head, color=ink)
