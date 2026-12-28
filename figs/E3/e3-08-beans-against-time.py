"""E3, Chapter 8. The green that is left: two measured values for beans, and two lines computed from published constants for a puree."""

from _e3_08 import FULL, GREEN, INK, OLIVE, dashed, figure, graph, np, page, words


@figure("e3-08-beans-against-time", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The share of the green that is left against the time at 100 degrees Celsius, for 60 minutes. At pH 5.5 it falls "
             "slowly to 78 percent. At pH 4.5 it falls to one half after 30 minutes and to a quarter after 60 minutes. Both lines are for coriander puree. "
             "Two dots for beans stand at 94 percent after 1 minute and 76 percent after 5 minutes, and a dashed line goes on from them to under 20 percent after 30 minutes.")
def beans_against_time(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 60), (0, 1), (1.2, 1.15, 13.0, 6.2), (0, 10, 20, 30, 40, 50, 60), (0, 0.25, 0.5, 0.75, 1), "minutes at 100 °C", "share of the green that is left", yl=("0", "0.25", "0.5", "0.75", "1"))
    t = np.linspace(0, 60, 121)
    for k, color in ((0.0042, GREEN), (0.0233, OLIVE)):
        f.trace(t, np.exp(-k * t), color, 2.2)
    f.trace(t, np.exp(-0.0562 * t), INK, 1.4, dash="dashed")                    # through the second point of the beans
    for m, share in ((1, 0.944), (5, 0.755)):                                 # aamir2013, after Olson and Dietrich
        c.circle(f.P((m, share)), 0.09, color=None, fill=INK)
    dashed(c, f.P((29.75, 0)), f.P((29.75, 0.5)))
    dashed(c, f.P((0, 0.5)), f.P((29.75, 0.5)))
    words(c, *f.P((46, 0.9)), "puree, pH 5.5", color=GREEN)
    words(c, *f.P((46, 0.43)), "puree, pH 4.5", color=OLIVE)
    words(c, *f.P((13.5, 0.30)), "beans", color=INK)
