"""M1, Chapter 7: rate with the square root."""

from _m1_07 import ONE, TWO, dot, graph, lines, page, words

from chb.figlib import FULL, figure


H = 2.3


@figure("m1-07-rate-with-the-square-root", size=(FULL, H), aspect="auto", kind="graph",
        alt="Axes in equal factors. Against the amount of initiator from a sixteenth to sixteen times, the speed climbs from a quarter to four times, and the "
            "length falls from four times to a quarter. The two lines cross at the first flask.")
def root(c):
    page(c, FULL, H)
    ticks = [-4, -2, 0, 2, 4]
    f = graph(c, (-4, 4), (-2.3, 2.3), (1.5, 1.15, 9.0, 5.1), ticks, (-2, -1, 0, 1, 2), "initiator, as a multiple of the first flask", "speed and length, as multiples",
              xl=["1/16", "1/4", "1", "4", "16"], yl=["1/4", "1/2", "1", "2", "4"])
    c.path([f(-4, -2), f(4, 2)], color=ONE, width=1.9)
    c.path([f(-4, 2), f(4, -2)], color=TWO, width=1.9, dash="dashed")
    dot(c, f(2, 1), "circle", ONE)
    dot(c, f(2, -1), "square", TWO)
    words(c, 9.3, f(0, 2)[1], "speed, slope 1/2", ONE, "right")
    words(c, 9.3, f(0, -2)[1], r"length, slope $-$1/2", TWO, "right")
    lines(c, 9.3, 3.1, ("Four times the starter:", "twice the speed,", "half the length"), "mutedtext", "right")
