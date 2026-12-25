"""P6, Chapter 12, fig:ups-loop. The shape of the curve of force and length for one opening and one closing. Drawn, not measured."""

from _p6_12 import BACK, ENERGY, FULL, GREY, MANY, SMALL, WAY, graph, page, tint, words

from chb.figlib import figure


@figure("p6-12-force-and-length", size=(FULL, 2.8), kind="graph",
        alt="The force against the length, without numbers. Going out, the force climbs, drops a little when the zip opens and climbs "
        "again. Coming back, it closes at a lower force. The area between the two ways is filled and named waste.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.4, 1.2, 11.2, 6.2), (0, 10), (0, 10), [], [], "length", "force")
    def out(x):
        return 0.42 * x + 0.16 * x * x if x < 5.2 else 6.51 - 0.9 * min((x - 5.2) / 0.5, 1) + max(x - 5.7, 0) * 0.22 + 0.13 * max(x - 6.6, 0) ** 2
    def back(x):
        if x < 4.2 or x >= 8.4:
            return out(x)
        return out(4.2) - 0.3 * (x - 4.2) / 0.8 if x < 5 else out(4.2) - 0.3 + (out(8.4) - out(4.2) + 0.3) * (x - 5) / 3.4
    xs = [0.02 * i for i in range(501)]
    loop = [x for x in xs if 4.2 <= x <= 8.4]
    c.path([g(x, out(x)) for x in loop] + [g(x, back(x)) for x in reversed(loop)], closed=True, color=None, fill=tint(MANY, 0.7), layer=BACK)
    c.path([g(x, back(x)) for x in xs], color=WAY, width=1.8, dash="dashed")
    c.path([g(x, out(x)) for x in xs], color=ENERGY, width=2.0)
    words(c, *g(4.9, 6.9), "the zip opens", pos="left", color=ENERGY)
    words(c, *g(5.1, 3.6), "the zip closes", pos="right", color=WAY)
    words(c, *g(8.2, 3.9), "waste", pos="right", color=MANY)
    c.segment(g(8.15, 4.0), g(6.4, 5.4), color=MANY, width=0.7)
    words(c, *g(2.4, 1.0), "the handles stretch", pos="right", size=SMALL, color=GREY)
    words(c, *g(9.9, 0.6), "drawn, not measured", pos="left", size=SMALL, color=GREY)
