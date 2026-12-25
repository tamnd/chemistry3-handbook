"""F6, Chapter 4, fig:phg-cork-slider. The grains that must be added in water, for a strip of 6 grains and each density. The still picture of the moving figure phg-cork-slider."""

from _f6_04 import FULL, GREY, INK, SOURCE, dot, figure, page, say, tint


CORK = 6 / (6 + 28)                                             # the strip pushes away 34 grains of water


def added(d):
    """The grains that bring the balance to rest when the strip of 6 grains has the density d."""
    return 6 * (1 / d - 1)


assert round(added(CORK), 6) == 28 and round(added(0.5), 6) == 6 and round(added(0.25), 6) == 18 and added(1) == 0


@figure("f6-04-cork-slider", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A graph. Along the foot the density of the strip compared with water, from 0 to 1. Upward the grains that must be "
            "added, from 0 to 60. The curve falls steeply, from 54 at 0.1 to 6 at 0.5 and 0 at 1. A dot on it is the strip of "
            "Guyton: density 0.176, 28 grains.")
def cork_slider(c):
    page(c, FULL, 2.85)
    X = lambda d: 1.6 + 10.6 * d
    Y = lambda n: 1.35 + 0.088 * n
    for n in range(0, 61, 20):
        c.segment((X(0), Y(n)), (X(1), Y(n)), color=tint(GREY, 0.75), width=0.6)
        say(c, X(0) - 0.15, Y(n), str(n), pos="left", color=GREY)
    for k in range(0, 11, 2):
        c.segment((X(k / 10), Y(0) - 0.08), (X(k / 10), Y(0)), color=GREY, width=1.0)
        say(c, X(k / 10), Y(0) - 0.38, f"{k / 10:.1f}", color=GREY)
    c.path([(X(0), Y(62)), (X(0), Y(0)), (X(1) + 0.2, Y(0))], color=GREY, width=1.2)
    c.path([(X(d / 200), Y(added(d / 200))) for d in range(20, 201)], color=INK, width=2.0)
    c.path([(X(CORK), Y(0)), (X(CORK), Y(28)), (X(0), Y(28))], color=SOURCE, width=1.0, dash="dashed")
    dot(c, X(CORK), Y(28), r=0.13)
    say(c, X(CORK) + 0.3, Y(28) + 0.25, "the strip of Guyton: 28 grains, density 0.18", pos="right", color=SOURCE)
    say(c, X(0.52), Y(17), "a strip of 6 grains, denser and denser", pos="right")
    say(c, X(1), Y(0) + 0.72, "as dense as water: 0 grains", pos="left")
    say(c, X(0.5), 0.35, "density of the strip, compared with water", color=GREY)
    say(c, X(0) + 0.15, Y(60) + 0.4, "grains to add on the side with the cork, in water", pos="right", color=GREY)
