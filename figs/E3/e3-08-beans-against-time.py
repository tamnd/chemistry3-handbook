"""E3, Chapter 8. The green that is left, computed from two published constants."""

from _e3_08 import FULL, GREEN, OLIVE, dashed, figure, graph, np, page, words


@figure("e3-08-beans-against-time", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The share of the green that is left against the time at 100 degrees Celsius, for 60 minutes. At pH 5.5 it falls "
             "slowly to 78 percent. At pH 4.5 it falls to one half after 30 minutes and to a quarter after 60 minutes.")
def beans_against_time(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 60), (0, 1), (1.2, 1.15, 13.0, 6.2), (0, 10, 20, 30, 40, 50, 60), (0, 0.25, 0.5, 0.75, 1), "minutes at 100 °C", "share of the green that is left", yl=("0", "0.25", "0.5", "0.75", "1"))
    t = np.linspace(0, 60, 121)
    for k, color in ((0.0042, GREEN), (0.0233, OLIVE)):
        f.trace(t, np.exp(-k * t), color, 2.2)
    dashed(c, f.P((29.75, 0)), f.P((29.75, 0.5)))
    dashed(c, f.P((0, 0.5)), f.P((29.75, 0.5)))
    words(c, *f.P((46, 0.9)), "pH 5.5", color=GREEN)
    words(c, *f.P((46, 0.43)), "pH 4.5", color=OLIVE)
