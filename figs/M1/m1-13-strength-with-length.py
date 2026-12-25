"""M1, Chapter 13, fig:hrd-strength-with-length. The measured work that breaks a plastic against the share of short chains."""

from _m1_13 import ONE, dot, graph, page, share, tint, words

from chb.figlib import FULL, figure


DATA = ((0, 3.7, 0.3), (10, 2.0, 0.1), (30, 2.2, 0.2), (50, 1.1, 0.1))


@figure("m1-13-strength-with-length", size=(FULL, 2.6), kind="graph",
        alt="Work to break in megajoules per cubic metre against the share of short chains. Measured: 3.7 at 0 percent, 2.0 at 10, 2.2 at 30, and 1.1 at 50. Each point has a bar for its scatter, 0.1 to 0.3.")
def strength(c):
    page(c, FULL, 2.6)
    f = graph(c, (-3, 55), (0, 4.4), (1.3, 1.3, 13.2, 5.8), [0, 10, 20, 30, 40, 50], [0, 1, 2, 3, 4], "share of short chains, percent of the mass", "work to break, MJ/m³", down=0.95)
    c.path([f(x, y) for x, y, _ in DATA], color=tint(ONE, 0.5), width=1.0)
    for x, y, e in DATA:
        p, q = f(x, y - e), f(x, y + e)
        c.segment(p, q, color=ONE, width=1.3)
        for r in (p, q):
            c.segment((r[0] - 0.12, r[1]), (r[0] + 0.12, r[1]), color=ONE, width=1.3)
        dot(c, f(x, y), "circle", ONE, r=0.11)
        words(c, f(x, y)[0] + 0.25, f(x, y)[1] + 0.25, f"{y:.1f}", ONE, "right")
