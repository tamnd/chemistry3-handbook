"""Q1, Chapter 3, fig:ope-squeeze-one-widen-other, the still picture of interactive/squeeze-one-widen-other: a bell with a spread of 0.1 nm and one of 0.2 nm."""

from _q1_03 import GREY, INK, KINETIC, SQUARE, W95, frame, math, page, text, under

from chb.figlib import figure

H = 2.2


def bell(s):
    return lambda x: math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


@figure("q1-03-squeeze-one-widen-other", size=(W95, H), kind="graph",
        alt="Left: the chance of each place, from minus 0.6 to 0.6 nanometres. A low wide dashed hill has been pressed together to a high narrow full one. Right: the chance of each momentum. Here the dashed hill is the high "
            "narrow one, and the full hill is low and wide.")
def squeeze(c):
    page(c, W95, H)
    f = frame(c, (-0.6, 0.6), (0, 4.3), (0.5, 1.35, 5.8, 4.9))
    f.axes("x", "", "", "", xticks=(-0.4, -0.2, 0, 0.2, 0.4), yticks=(), over=0.15)
    under(c, f, bell(0.1), -0.6, 0.6)
    f.curve(bell(0.2), -0.6, 0.6, color=GREY, width=1.4, dash="dashed")
    f.curve(bell(0.1), -0.6, 0.6, color=SQUARE, width=1.9)
    text(c, 3.15, 5.3, r"place, nm: $\Delta x = 0.1$", SQUARE)
    for s, x in ((1, 1.25), (-1, 5.05)):
        c.arrow((x, 3.6), (x + 0.95 * s, 3.6), color=INK, width=1.6)
    g = frame(c, (-16, 16), (0, 0.172), (7.0, 1.35, 12.3, 4.9))
    g.axes("p", "", "", "", xticks=(-10, -5, 0, 5, 10), yticks=(), over=0.15)
    under(c, g, bell(5), -16, 16, KINETIC, 0.85)
    g.curve(bell(2.5), -16, 16, color=GREY, width=1.4, dash="dashed")
    g.curve(bell(5), -16, 16, color=KINETIC, width=1.9)
    text(c, 9.65, 5.3, r"momentum, $\hbar$/nm: $\Delta p = 5$", KINETIC)
    c.arrow((8.75, 3.6), (7.75, 3.6), color=INK, width=1.6)
    c.arrow((10.55, 3.6), (11.55, 3.6), color=INK, width=1.6)
