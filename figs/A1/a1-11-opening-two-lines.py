"""A1, Chapter 11, fig:cal-opening. Two calibrations with ten points and one value of r squared."""

from _a1_11 import ANALYTE, STRUT, W, page, plot, dots
from _a1_11_two import CURVED, X, fit, STRAIGHT

from chb.figlib import FULL, figure


@figure("a1-11-opening-two-lines", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Two plots beside each other, A and B. Each has ten blue points that climb from left to right, with a straight line through them, and below each stands r squared "
            "equal to 0.99. In A the points jump about the line. In B they lie in a smooth row that is a little bent.")
def two(c):
    page(c, FULL, 2.55)
    for k, (name, y) in enumerate((("A", STRAIGHT), ("B", CURVED))):
        x0 = 0.95 + k * W / 2
        f = plot(c, (x0, 1.75, x0 + 5.4, 5.65), (0, 11), (0, 0.7), range(0, 11, 2), (0, 0.2, 0.4, 0.6), "amount of dye, mg/L", "signal")
        a, b, *_ = fit(y)
        f.curve(lambda t, a=a, b=b: a + b * t, 0.4, 10.6, color="ink", width=1.3)
        dots(f, X, y)
        c.text((x0 + 0.4, 5.25), STRUT + r"\textbf{" + name + "}")
        c.text((x0 + 2.7, 0.3), "$r^2 = 0.99$", color=ANALYTE)
