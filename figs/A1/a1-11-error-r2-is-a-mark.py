"""A1, Chapter 11, fig:cal-error-r2. A bent set with r squared 0.996, and the error of each glass that is read back."""

from _a1_11 import ANALYTE, GREY, STRUT, WRONG, best, dots, page, plot, tint

from chb.figlib import FULL, figure

X = range(1, 9)
Y = (0.049, 0.095, 0.139, 0.180, 0.219, 0.255, 0.289, 0.320)
a, b, _, r2, _ = best(X, Y)
OFF = [100 * ((y - a) / b - x) / x for x, y in zip(X, Y, strict=True)]
assert round(r2, 3) == 0.996 and [round(v) for v in OFF][:5] == [-22, -2, 3, 4, 3], OFF


@figure("a1-11-error-r2-is-a-mark", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Left: eight points on a slightly bent row and a straight line through them, with r squared 0.996. Right: bars with the error of each glass when it is read back on this line. The first glass comes out 22 percent "
            "too low, the others are off by 1 to 4 percent.")
def mark(c):
    page(c, FULL, 2.45)
    f = plot(c, (1.0, 1.2, 6.3, 5.1), (0, 8.8), (0, 0.37), (0, 2, 4, 6, 8), (0, 0.1, 0.2, 0.3), "mg/L", "signal")
    f.curve(lambda t: a + b * t, 0, 8.7, color=GREY, width=1.8)
    dots(f, X, Y)
    c.text(tuple(f(4.6, 0.06)), r"$r^2 = 0.996$", pos="right")
    g = plot(c, (7.9, 1.2, 13.2, 5.1), (0, 8.8), (-26, 10), (2, 4, 6, 8), (-20, -10, 0, 10), "mg/L", r"error of the value, \%", yl=("$-20$", "$-10$", "0", "10"))
    g.c.segment(tuple(g(0, 0)), tuple(g(8.8, 0)), color="ink", width=1.1)
    for x, v in zip(X, OFF, strict=True):
        ink = WRONG if v < -10 else ANALYTE
        c.polygon([tuple(g(x - 0.3, 0)), tuple(g(x + 0.3, 0)), tuple(g(x + 0.3, v)), tuple(g(x - 0.3, v))], fill=tint(ink, 0.45), color=ink, width=0.9)
    c.text(tuple(g(1.55, -21)), STRUT + r"$-22$ \%", pos="right", color=WRONG)
