"""A1, Chapter 11, fig:cal-problem-funnel. Six standards with one error in percent, and what a line with equal votes leaves."""

from _a1_11 import ANALYTE, GREY, WRONG, STRUT, best, dots, page, plot, rests

from chb.figlib import FULL, figure

X, Y = (1, 2, 5, 10, 20, 50), (0.0101, 0.0197, 0.0506, 0.0990, 0.2030, 0.4900)
a, b, *_, d = best(X, Y)
assert (round(a, 5), round(b, 6)) == (0.00157, 0.009807)


@figure("a1-11-problem-funnel", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Left: six points at 1, 2, 5, 10, 20 and 50 milligrams per litre with a line through them. Right: what is left, in thousandths: "
            + ", ".join(f"{1000 * v:.1f}" for v in d) + ". The three thin glasses crowd at the left.")
def funnel(c):
    page(c, FULL, 2.4)
    f = plot(c, (1.0, 1.25, 6.2, 5.0), (0, 54), (0, 0.55), (0, 10, 20, 30, 40, 50), (0, 0.2, 0.4), "mg/L", "signal")
    f.curve(lambda t: a + b * t, 0, 53, color=GREY, width=1.8)
    dots(f, X, Y)
    g = plot(c, (7.8, 1.25, 13.2, 5.0), (0, 54), (-7, 7), (0, 10, 20, 30, 40, 50), (-5, 0, 5), "mg/L", r"what is left, $\times 10^{-3}$", yl=("$-5$", "0", "5"))
    rests(g, X, [1000 * v for v in d], ANALYTE, 0.09)
