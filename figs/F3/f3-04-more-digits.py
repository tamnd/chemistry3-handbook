"""F3, Chapter 4, fig:tru-more-digits. The same two displays in two worlds: in each another scale is right."""

from _f3_04 import MEAN, READ, SPREAD, tint

from chb.figlib import FULL, figure

COARSE, FINE = 150, 153.27                             # the two displays, in g, as in the box
WORLDS = (("(a) the apple has 150.2 g", 150.2), ("(b) the apple has 153.3 g", 153.3))
assert round(WORLDS[0][1]) == COARSE and abs(FINE - WORLDS[1][1]) < 0.05


@figure("f3-04-more-digits", size=(FULL, 1.6), kind="drawing",
        alt="Two pictures of one axis from 149 to 154 grams. In both, a wide box marks the display 150 g and a thin line the "
            "display 153.27 g. In the first the dashed line of the true mass, 150.2 g, runs through the wide box. In the "
            "second it is at 153.3 g, on the thin line.")
def more_digits(c):
    unit = 2.6
    for k, (words, true) in enumerate(WORLDS):
        x0 = 17.5 * k

        def x(v, x0=x0):
            return x0 + unit * (v - 149)

        c.segment((x0, 0), (x(154), 0), width=0.7)
        for t in range(149, 155):
            c.segment((x(t), 0), (x(t), -0.18), width=0.6)
            c.text((x(t), -0.6), str(t), pos="center", size="footnotesize")
        c.polygon([(x(149.5), 0.3), (x(150.5), 0.3), (x(150.5), 1.5), (x(149.5), 1.5)], fill=tint(READ, 0.6), color=READ,
                  width=0.8)
        c.text((x(150.65), 0.9), "150 g", pos="right", gap=0, color=READ)
        c.segment((x(FINE), 0.3), (x(FINE), 1.5), color=SPREAD, width=2.0)
        c.text((x(FINE) - 0.35, 0.9), "153.27 g", pos="left", gap=0, color=SPREAD)
        c.path([(x(true), 0), (x(true), 2.4)], color=MEAN, width=1.2, dash="dashed")
        c.text((x(true), 2.8), "true", pos="center", color=MEAN)
        c.text((x(151.5), -1.6), words, pos="center")
