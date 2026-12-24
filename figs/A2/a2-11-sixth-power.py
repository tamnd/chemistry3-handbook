"""A2, Chapter 11, fig:noe-sixth. The effect against the distance, 100 at 2 angstroms."""

from _a2_11 import FULL, GREY, NOE, PROTON, Sheet, figure, fmt, np, page, words


@figure("a2-11-sixth-power", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A curve of the effect against the distance from 2 to 5.2 angstroms. It starts at 100 for 2 angstroms and falls steeply. Four "
            "points stand on it: 26 at 2.5, 8.8 at 3, 1.6 at 4 and 0.4 at 5 angstroms.")
def curve(c):
    page(c, FULL, 3.1)
    s = Sheet(c, (1.6, 13.1, 1.25, 7.2), 1.9, 5.2, "", (2, 2.5, 3, 3.5, 4, 4.5, 5), "distance between the two protons in Å", PROTON)
    y = lambda v: s.y(0.93 * v / 100)
    c.segment((1.6, y(0)), (1.6, 7.2), color="ink", width=0.6)
    for t in (0, 20, 40, 60, 80, 100):
        c.tick((1.6, y(t)), (1, 0), length=5)
        c.label((1.6, y(t)), fmt(t), pos="left", size="footnotesize", gap=3.4, tick=True)
    words(c, 1.6, 7.5, "effect")
    r = np.linspace(2, 5.2, 160)
    c.path([(s.x(v), y(100 * (2 / v) ** 6)) for v in r], color=PROTON, width=1.8)
    for v, t in ((2.5, "26"), (3, "8.8"), (4, "1.6"), (5, "0.4")):
        p = (s.x(v), y(100 * (2 / v) ** 6))
        c.point(p, color=NOE, r=3)
        words(c, p[0] + 0.2, p[1] + 0.42, t)
    c.segment((s.x(2), y(0)), (s.x(2), y(100)), color=GREY, width=0.6, dash="dashed")
    words(c, s.x(2) + 1.7, y(97), "100 at 2 Å")
