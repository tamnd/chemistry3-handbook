"""Q2, Chapter 7, fig:cnf-shares-t. The share of anti butane from 40 to 1200 K, for one anti shape and two gauche shapes that lie 2.76 kJ/mol higher."""
from _q2_07 import FULL, GREY, XTB, dashes, figure, graph, measured, np, page, shares, through, words


@figure("q2-07-shares-of-butane", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph with the temperature from 0 to 1200 K to the right and the share of anti butane from 0 to 100 percent upwards. The line starts at 100 percent, falls through 93 percent at 100 K, 60 percent at 298 K and 41 percent at 1000 K, and comes near to a dashed line at 33 percent.")
def share(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.0, 1.15, 12.6, 6.45), (0, 1200), (0, 100), range(0, 1201, 200), range(0, 101, 20), "temperature, K", "share of anti, percent")
    of = lambda t: 100 * shares([(1, 0), (2, 2.76)], t)[0]  # noqa: E731
    through(c, f, [(0, 100)] + [(t, of(t)) for t in np.linspace(15, 1200, 200)], color=XTB, width=2.0)
    dashes(c, f(0, 100 / 3), f(1200, 100 / 3))
    words(c, *f(1190, 26), "one third: only the number of shapes counts", pos="left", gap=0, color=GREY)
    for t in (100, 298.15, 1000):
        measured(c, [f(t, of(t))], color=XTB)
        words(c, *f(t + 12, of(t) + 5), f"{t:.0f} K: {of(t):.1f} \\%", pos="right", gap=0)
