"""T2, Chapter 5, fig:cnv-summary-numbers. The film, the number, the curve and the scale."""

from _t2 import HEAT, MOLECULES, MOMENTUM, STILL, WATER, flux, hatch, words
from _t2_05 import BACK, FILL, eddy, page, rect, stream, tank

from chb.figlib import FULL, figure


@figure("t2-05-summary-numbers", size=(FULL, 2.9), kind="drawing",
        alt="Four small pictures. A wall with a thin film and an arrow of heat through it. A large and a small arrow that stand over each "
            "other as a fraction. A graph on which three kinds of points lie on one line. A small tank and a large tank.")
def views(c):
    page(c, FULL, 2.9)
    for i, (name, says_) in enumerate((("the film", ["the wall feels only", "a thin still layer"]), ("the number", ["two effects,", "one divided by the other"]),
                                       ("the curve", ["one line for all pipes", "and three fluxes"]), ("the scale", ["one thing can stay,", "not all of them"]))):
        x = 0.25 + 3.3 * i
        c.path([(x, 1.8), (x + 3.05, 1.8), (x + 3.05, 6.1), (x, 6.1), (x, 1.8)], color="mutedtext", width=0.6)
        words(c, x + 1.52, 6.6, name)
        words(c, x + 1.52, 1.0, says_, colour="mutedtext")
    # the film
    x = 0.25
    hatch(c, x + 0.25, 2.1, x + 0.75, 5.8)
    rect(c, x + 0.75, 2.1, x + 2.8, 5.8, colour=None, fill=WATER, k=0.85, width=0, layer=BACK)
    rect(c, x + 0.75, 2.1, x + 1.05, 5.8, colour=None, fill=STILL, k=0.55, width=0, layer=FILL)
    for z in (2.7, 3.7, 5.2):
        stream(c, (x + 1.7, z - 0.4), (x + 1.7, z + 0.4))
        stream(c, (x + 2.3, z - 0.5), (x + 2.3, z + 0.5), width=1.4)
    flux(c, (x + 0.6, 4.4), (x + 1.6, 4.4), "heat", width=1.6)
    # the number
    x += 3.3
    eddy(c, x + 0.95, 4.95, 0.6, start=1, width=1.7)
    words(c, x + 1.7, 4.95, "carries", pos="right", colour=WATER)
    c.segment((x + 0.3, 4.0), (x + 2.75, 4.0), color="ink", width=1.4)
    for k in range(4):
        stream(c, (x + 0.4, 2.7 + 0.3 * k), (x + 0.6 + 0.28 * k, 2.7 + 0.3 * k), colour=MOMENTUM)
    words(c, x + 1.7, 3.1, "holds", pos="right", colour=MOMENTUM)
    # the curve
    x += 3.3
    c.path([(x + 0.4, 5.8), (x + 0.4, 2.2), (x + 2.85, 2.2)], color="ink", width=1.0)
    line = lambda a: (x + 0.4 + a, 5.2 - 0.9 * a)                                                  # noqa: E731
    c.path([line(0.15), line(2.35)], color="ink", width=1.2)
    for k, a in enumerate((0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.1)):
        p, ink = line(a), (MOMENTUM, HEAT, MOLECULES)[k % 3]
        c.circle((p[0], p[1] + (0.07 if k % 2 else -0.07)), 0.09, fill=ink, color="ink", width=0.5)
    # the scale
    x += 3.3
    tank(c, x + 0.2, 2.2, 0.45, width=1.0)
    tank(c, x + 1.0, 2.2, 1.85, 3.3)
