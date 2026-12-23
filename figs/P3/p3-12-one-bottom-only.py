"""P3, Chapter 12, fig:ext-one-bottom-only. A road that bends up everywhere, and a land with two valleys."""

from _p3_12 import BAD, GIBBS, GREY, cross, page, ph, valley, words

from chb.figlib import FULL, figure

COLOURS = "real"


def two(x):
    """A land with a high valley on the left and a lower one on the right."""
    return 40 * (x - 0.22) ** 2 * (x - 0.78) ** 2 * 1.6 - 0.75 * x


@figure("p3-12-one-bottom-only", size=(FULL, 2.5), kind="graph",
        alt="Two landscapes. On the left a curve that bends upwards everywhere, with balls that roll from both sides to one lowest "
            "point. On the right a curve with two valleys and a hill between them, where a ball is caught in the higher valley. A red "
            "cross marks it: no reaction of ideal gases has it.")
def one_bottom(c):
    page(c, FULL, 2.5)
    f = ph.Frame(c, (0, 1), (-2.6, 0.2), box=(0.6, 1.0, 6.0, 5.3))
    f.curve(lambda x: valley(x, -1.2), 0, 1, color=GIBBS, width=2.0, n=400)
    ys = [two(k / 400) for k in range(401)]
    lows = [k for k in range(1, 400) if ys[k] < ys[k - 1] and ys[k] < ys[k + 1]]
    assert len(lows) == 2 and ys[lows[0]] > ys[lows[1]] + 0.3
    g = ph.Frame(c, (0, 1), (min(ys) - 0.15, max(ys) + 0.1), box=(7.4, 1.0, 12.8, 5.3))
    g.curve(two, 0, 1, color=GREY, width=2.0, n=400)
    r = 0.16
    for x, d in ((0.12, 1), (0.95, -1)):
        p = f(x, valley(x, -1.2))
        c.circle((p[0] + 0.12 * d, p[1] + r + 0.03), r, color="ink", width=0.8, fill="white")
        q = f(x + 0.17 * d, valley(x + 0.17 * d, -1.2))
        c.arrow((p[0] + 0.42 * d, p[1] + 0.05), (q[0] + 0.05 * d, q[1] + 0.3), color="muted", width=1.0)
    p = f(0.62, valley(0.62, -1.2))
    c.circle((p[0], p[1] + r + 0.03), r, color="ink", width=0.8, fill="ink")
    p = g(lows[0] / 400, ys[lows[0]])
    c.circle((p[0], p[1] + r + 0.03), r, color="ink", width=0.8, fill="ink")
    words(c, (p[0], p[1]), "caught", pos="below", gap=5)
    words(c, (3.3, 0.45), "one lowest point")
    words(c, (10.1, 0.45), "not with ideal gases", color=BAD)
    cross(c, (12.35, 5.45))
