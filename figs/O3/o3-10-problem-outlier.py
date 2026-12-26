"""O3, Chapter 10, fig:may-problem-outlier. Eight partners of a model, one of them 300 times too slow."""

from _o3_10 import GREY, IN, OUT, dots, math, model, np, page, plot, spot, words

from chb.figlib import FULL, figure

H = 3.2
_R = np.random.default_rng(10)
FORETOLD = np.array([-2.6, -1.7, -0.4, 0.8, 1.9, 3.1, 4.2, 5.3])
MEASURED = FORETOLD + _R.uniform(-0.45, 0.45, 8)
MEASURED[4] = FORETOLD[4] - math.log10(300)


@figure("o3-10-problem-outlier", size=(FULL, H), kind="graph",
        alt="Eight points against the line of a perfect hit. Seven lie close to it. The fifth, foretold at 1.9, was measured at -0.6 and lies far below the line.")
def outlier(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 1.25, 10.4, 7.1), (-4, 6), (-4, 6), range(-4, 7, 2), range(-4, 7, 2), r"$\lg k$, foretold", r"$\lg k$, measured")
    c.segment(spot(f, -4, -4), spot(f, 6, 6), color=GREY, width=1.0)
    pts = list(zip(FORETOLD, MEASURED, strict=True))
    dots(c, f, [p for k, p in enumerate(pts) if k != 4], IN, 0.1)
    dots(c, f, [pts[4]], OUT, 0.12)
    a, b = spot(f, 1.9, 1.9), spot(f, *pts[4])
    c.arrow(a - (0, 0.05), b + (0, 0.17), color=OUT, width=1.0)
    words(c, b[0] + 0.25, (a[1] + b[1]) / 2 - 0.15, "300 times too slow", OUT, "right")
    model(c, 13.2, 7.0)
