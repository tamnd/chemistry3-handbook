"""P5, Chapter 1, fig:wlt-what-the-machine-did. Two raw curves, the share and the absorbance."""

from _p5_01 import FULL, GREY, JUMP, SHAKE, Frame, figure, gauss, link, math, page, say, says

H = 3.3
LINES = ((0.35, 0.35), (0.62, 0.12))


def empty(x):
    """The lamp, the grating and the damp air of the room together."""
    return (0.25 + 0.7 * math.exp(-((x - 0.55) / 0.33) ** 2)) * (1 - 0.35 * gauss(x, 0.8, 0.05) - 0.22 * gauss(x, 0.15, 0.04)) + 0.02 * math.sin(38 * x)


def absorbance(x):
    return sum(a * gauss(x, m, 0.05) for m, a in LINES)


@figure("p5-01-what-the-machine-did", size=(FULL, H), kind="graph",
        alt="Four small graphs. Two at the left are bumpy: the light without the sample and the light with the sample. In the middle the share that passes is flat with two dips. At the right the absorbance is flat with two peaks. The dips of the damp air in the raw curves are gone.")
def draw(c):
    page(c, FULL, H)
    views = ((0.35, 4.65, "empty run", empty, GREY, 1.0), (0.35, 0.75, "with the sample", lambda x: empty(x) * 10 ** -absorbance(x), GREY, 1.0),
             (5.35, 2.7, "share that passes", lambda x: 10 ** -absorbance(x), JUMP, 1.1), (10.0, 2.7, "absorbance", absorbance, SHAKE, 0.45))
    for x, y, words, curve, colour, top in views:
        f = Frame(c, (0, 1), (0, top), (x, y, x + 3.3, y + 2.5))
        f.axes("", "", xticks=(), yticks=(), over=(0.1, 0.1))
        f.curve(curve, 0, 1, color=colour, width=1.6)
        say(c, x, y + 3.0, words, color="ink" if colour == GREY else colour)
    for y in (5.7, 2.2):
        c.arrow((3.95, y), (5.15, 4.35 if y > 4 else 3.55), color="ink", width=1.0)
    say(c, 4.55, 6.15, "divide", pos="center")
    c.arrow((8.85, 3.95), (9.75, 3.95), width=1.0)
    say(c, 9.3, 4.35, r"$-\log_{10}$", pos="center")
    says(c, 13.4, 0.3, "invented, computed at the right")
