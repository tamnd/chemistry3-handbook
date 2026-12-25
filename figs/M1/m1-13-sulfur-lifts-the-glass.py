"""M1, Chapter 13, fig:hrd-sulfur-lifts-the-glass. The glass transition of rubber against its bound sulfur, after Bekkedahl."""

from _m1_13 import TWO, dot, graph, minus, page, tint, words

from chb.figlib import FULL, figure


DATA = ((0, -72), (2, -72), (4, -62), (6, -53))


@figure("m1-13-sulfur-lifts-the-glass", size=(FULL, 2.6), kind="graph",
        alt="Glass transition of rubber against the bound sulfur in percent of the mass. Four measured points: minus 72 degrees Celsius at 0 and at 2 percent, minus 62 at 4, and minus 53 at 6 percent.")
def sulfur(c):
    page(c, FULL, 2.6)
    f = graph(c, (-0.4, 7), (-80, -45), (1.4, 1.3, 13.2, 5.8), [0, 2, 4, 6], [-80, -70, -60, -50], "bound sulfur, percent of the mass", "glass transition, °C", yl=[minus(t) for t in (-80, -70, -60, -50)],
              down=0.95)
    c.path([f(*p) for p in DATA], color=tint(TWO, 0.5), width=1.0)
    for x, t in DATA:
        dot(c, f(x, t), "circle", TWO, r=0.12)
        words(c, f(x, t)[0], f(x, t)[1] + 0.42, minus(t), TWO)
    words(c, *f(1, -76.5), "a band has few ties", "mutedtext")
