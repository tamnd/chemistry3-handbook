"""P3, Chapter 9, fig:ice-sulfur. The map of sulfur from 80 to 180 degrees in the numbers of Findlay (1904)."""

from _p3_09 import ENTROPY, HEAT, LIQUID, SOLID, WATER, dot, draw, graph, page, tint, words

from chb.figlib import FULL, figure

HIGH = (151, 1288)


@figure("p3-09-sulfur-four-corners", size=(FULL, 3.3), aspect="auto", kind="phase-map",
        alt="Pressure against temperature from 80 to 180 degrees. Two lines start at the bottom at 95.5 and 120 degrees, lean to the right and meet at 151 degrees and 1288 atmospheres. Between them is the narrow field of monoclinic sulfur. "
            "Rhombic sulfur is at the left, liquid at the right. A dotted line from an open circle at 114.5 degrees goes to the same corner.")
def sulfur(c):
    page(c, FULL, 3.3)
    f = graph(c, (80, 180), (0, 1600), (1.4, 1.15, 12.9, 7.6), (80, 100, 120, 140, 160, 180), (0, 500, 1000, 1500), "temperature in °C", "pressure in atm", left=1.25)
    slope = (HIGH[0] - 114.5) / HIGH[1]
    assert 0.04 < (HIGH[0] - 95.5) / HIGH[1] < 0.05 and round((HIGH[0] - 120) / HIGH[1], 3) == 0.024
    end = (HIGH[0] + slope * (1600 - HIGH[1]), 1600)
    P = lambda pts: [tuple(f(*q)) for q in pts]
    c.path(P([(80, 0), (95.5, 0), HIGH, end, (80, 1600)]), closed=True, fill=SOLID, color=None)
    c.path(P([(95.5, 0), (120, 0), HIGH]), closed=True, fill=tint(ENTROPY, 0.82), color=None)
    c.path(P([(120, 0), HIGH, end, (180, 1600), (180, 0)]), closed=True, fill=LIQUID, color=None)
    draw(c, f, [(95.5, 0), HIGH], "ink", 2.4)
    draw(c, f, [(120, 0), HIGH], "ink", 2.4)
    draw(c, f, [HIGH, end], "ink", 2.4)
    draw(c, f, [(114.5, 0), HIGH], HEAT, 1.5, "dotted")
    for p in ((95.5, 0), (120, 0), HIGH):
        dot(c, f(*p), "ink", 0.12)
    dot(c, f(114.5, 0), HEAT, 0.12, True)
    words(c, *f(97, 1100), "rhombic", "#1D4ED8", size="normalsize")
    words(c, *f(160, 500), "liquid", WATER, size="normalsize")
    words(c, *f(110, 130), "monoclinic", ENTROPY)
    words(c, *f(154, 1245), "151 °C, 1288 atm", pos="right")
    words(c, *f(94, 70), "95.5 °C", pos="left", size="footnotesize")
    words(c, *f(123, 70), "120 °C", pos="right", size="footnotesize")
    words(c, *f(141, 210), "open circle: 114.5 °C", HEAT, pos="right", size="footnotesize")
