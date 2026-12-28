"""Q2, Chapter 11, fig:chg-halves. Two functions, their squares and their product, with the numbers of ex:chg-two-functions."""

from _q2_11 import BACK, FIELD, FULL, HYBRID, MARK, SMALL, exp, np, page, pi, pl, rect, sqrt, tint, words

from chb.figlib import figure


@figure("q2-11-share-by-halves", size=(FULL, 2.3), kind="graph",
        alt="Top, three hills over a line with two atoms: a low one at atom 1, a high one at atom 2, and one between them that is cut by a vertical line. Below, a bar of "
            "four pieces, 0.320 and 0.300 for atom 1, and 0.300 and 1.125 for atom 2.")
def fig(c):
    page(c, FULL, 2.3)
    d, a = 1.0, 2 * 0.693147                                            # one-dimensional hills with the overlap exp(-a d^2 / 2) = 1/2
    root = sqrt(2 * a / pi)
    assert abs(exp(-a * d * d / 2) - 0.5) < 1e-6
    f = pl.Frame(c, (-1.7, 2.7), (0, 1.15), box=(0.3, 2.0, 13.1, 5.3))
    x = np.linspace(-1.7, 2.7, 221)
    own, other, both = 0.32 * root * np.exp(-2 * a * x ** 2), 1.125 * root * np.exp(-2 * a * (x - d) ** 2), 0.6 * root * np.exp(-2 * a * (x - d / 2) ** 2)
    assert [round(float(v.sum() * (x[1] - x[0])), 3) for v in (own, other, both)] == [0.32, 1.125, 0.6]
    for y, color, part in ((own, HYBRID, x < 9), (other, FIELD, x < 9), (both, HYBRID, x <= d / 2 + 1e-9), (both, FIELD, x >= d / 2 - 1e-9)):
        c.path([f(float(x[part][0]), 0), *[f(float(u), float(v)) for u, v in zip(x[part], y[part])], f(float(x[part][-1]), 0)], closed=True, color=None,
               fill=tint(color, 0.8 if y is both else 0.6), opacity=0.8, layer=BACK)
        c.path([f(float(u), float(v)) for u, v in zip(x[part], y[part])], color=color, width=1.3, dash="dashed" if y is both else "solid")
    c.segment(f(-1.7, 0), f(2.7, 0), width=0.8)
    c.segment(f(d / 2, 0), f(d / 2, 0.75), color="ink", width=1.0)
    for u, s in ((0, "atom 1"), (d, "atom 2")):
        c.circle(f(u, 0), 0.09, color=None, fill="ink", layer=MARK)
        words(c, f(u, 0)[0], 1.65, s)
    words(c, f(-0.25, 0.36)[0], f(0, 0.42)[1], "square of the first", pos="left", color=HYBRID)
    words(c, f(1.32, 0)[0], f(0, 0.85)[1], "square of the second", pos="right", color=FIELD)
    words(c, f(d / 2, 0)[0] - 0.1, f(0, 0.86)[1], "twice the product", pos="left")
    k, at = 12.6 / 2.045, 0.4
    for v, color, light in ((0.32, HYBRID, 0.6), (0.3, HYBRID, 0.8), (0.3, FIELD, 0.8), (1.125, FIELD, 0.6)):
        rect(c, at, 0.6, at + k * v, 1.2, color="ink", fill=color, k=light, width=0.8)
        words(c, at + k * v / 2, 0.9, f"{v:.3f}")
        at += k * v
    words(c, 0.4 + k * 0.31, 0.25, "atom 1", size=SMALL)
    words(c, 0.4 + k * (0.62 + 0.71), 0.25, "atom 2", size=SMALL)
