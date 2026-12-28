"""Q2, Chapter 7, fig:cnf-optimizer. The fitted curve of butane with three starts and three ends. An end is the lowest point of the valley of its start."""
from _q2_07 import FIELD, FULL, HYBRID, INK, XTB, arrow, figure, fitted, graph, np, page, through, words


@figure("q2-07-error-optimizer-finds-lowest", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="The curve of butane from minus 30 to 210 degrees with three starts. A start at 20 degrees goes down to gauche at 65 degrees. A start at 105 degrees also goes down to gauche. A start at 135 degrees goes down to the deeper valley anti at 180 degrees.")
def ends(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.0, 1.15, 12.6, 6.7), (-30, 210), (0, 19), range(0, 181, 60), range(0, 16, 5), "angle of the middle bond, degrees", "energy, kJ/mol")
    through(c, f, [(a, fitted(a)) for a in np.linspace(-30, 210, 241)], color=INK, width=1.6)
    for a, stop, col, name in ((20, 58, FIELD, "start 1"), (105, 72, HYBRID, "start 2"), (135, 172, XTB, "start 3")):
        s = np.linspace(a, stop, 30)
        q = [(f(x, fitted(x))[0], f(x, fitted(x))[1] + 0.33) for x in s]
        c.path(q[2:-1], color=col, width=1.8)
        arrow(c, q[-2], q[-1], color=col, width=1.8)
        c.circle(f(a, fitted(a)), 0.13, color=col, fill=col, width=0.5)
        x, y = f(a, fitted(a))
        words(c, x + (0.75 if a != 105 else -0.75), y + 0.42, name, color=col)
    words(c, *f(65, 1.0), "gauche")
    words(c, *f(180, 1.6), "anti")
