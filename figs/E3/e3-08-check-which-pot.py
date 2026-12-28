"""E3, Chapter 8. Check question: which pot is the more acid one?"""

from _e3_08 import COMPUTED, FULL, INK, figure, graph, left, np, page, words


@figure("e3-08-check-which-pot", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two invented curves of the share of green against the time at 100 degrees Celsius. Curve A falls to one half "
             "after 20 minutes and to one eighth after 60 minutes. Curve B is still at 63 percent after 60 minutes.")
def check_which_pot(c):
    page(c, FULL, 2.5)
    f = graph(c, (0, 60), (0, 1), (1.2, 1.15, 13.0, 5.4), (0, 10, 20, 30, 40, 50, 60), (0, 0.25, 0.5, 0.75, 1), "minutes at 100 °C", "share of the green that is left", yl=("0", "0.25", "0.5", "0.75", "1"))
    t = np.linspace(0, 60, 121)
    for half, color, name, y in ((20, INK, "A", 0.27), (90, COMPUTED, "B", 0.78)):
        f.trace(t, left(t, half), color, 2.2)
        words(c, *f.P((49, y)), name, color=color)
