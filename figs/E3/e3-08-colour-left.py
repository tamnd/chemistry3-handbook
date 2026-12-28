"""E3, Chapter 8. The law of first order on two scales."""

from _e3_08 import BLUE, FULL, RED, VIOLET, figure, graph, left, np, page, words


@figure("e3-08-colour-left", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs of the share that is left against the time from 0 to 16 hours, for half-lives of 1, 4 and 16 hours. On "
             "the even scale at the left there are three curves. On the logarithmic scale at the right they are three straight "
             "lines.")
def colour_left(c):
    page(c, FULL, 2.9)
    t = np.linspace(0, 16, 161)
    sets = ((1, RED), (4, VIOLET), (16, BLUE))
    f = graph(c, (0, 16), (0, 1), (1.0, 1.15, 6.4, 6.3), (0, 4, 8, 12, 16), (0, 0.5, 1), "time / h", "share left, even scale", yl=("0", "0.5", "1"))
    g = graph(c, (0, 16), (-3, 0), (8.0, 1.15, 13.1, 6.3), (0, 4, 8, 12, 16), (-3, -2, -1, 0), "time / h", "share left, log scale", yl=("0.001", "0.01", "0.1", "1"))
    for half, color in sets:
        f.trace(t, left(t, half), color, 2.0)
        u = t if half > 1 else t[t <= 3 / np.log10(2)]
        g.trace(u, np.log10(left(u, half)), color, 2.0)
    for (x, y), name, color in (((2.1, 0.12), "1 h", RED), ((7.2, 0.4), "4 h", VIOLET), ((10.5, 0.74), "16 h", BLUE)):
        words(c, *f.P((x, y)), name, color=color)
    for (x, y), name, color in (((6.4, -2.6), "1 h", RED), ((11, -1.05), "4 h", VIOLET), ((11, -0.4), "16 h", BLUE)):
        words(c, *g.P((x, y)), name, color=color)
