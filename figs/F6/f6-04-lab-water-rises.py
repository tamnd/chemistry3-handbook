"""F6, Chapter 4, fig:phg-lab-rises. An invented run of the lab: the height of the water in a jar of 12 cm, day by day, and a fifth of the height."""

from _f6_04 import GREY, INK, SLIP, TODAY, figure, math, page, say, tint


def level(day):
    """The invented height of the water in cm: it comes near to 21 percent of 12 cm."""
    return 12 * 0.21 * (1 - math.exp(-day / 1.6))


assert round(12 * 0.21, 1) == 2.5 and level(7) < 12 * 0.21


@figure("f6-04-lab-water-rises", size=(4.77, 2.5), aspect="auto", kind="graph",
        alt="A graph with the days 0 to 7 along the foot and the height of the water in centimetres from 0 to 3 upward. Seven open "
            "points, marked as invented, rise fast at first and then slowly, up to about 2.5. A dashed line at 2.5 has the words: a "
            "fifth of 12 cm. Points of the empty jar stay near 0.")
def lab_water_rises(c):
    page(c, 4.77, 2.5)
    M = 2.54 * 4.77
    X = lambda d: 1.35 + 1.4 * d
    Y = lambda h: 1.25 + 1.45 * h
    for h in range(4):
        c.segment((X(0), Y(h)), (X(7.2), Y(h)), color=tint(GREY, 0.75), width=0.6)
        say(c, X(0) - 0.15, Y(h), str(h), pos="left", color=GREY)
    for d in range(8):
        c.segment((X(d), Y(0) - 0.08), (X(d), Y(0)), color=GREY, width=1.0)
        say(c, X(d), Y(0) - 0.35, str(d), color=GREY)
    c.path([(X(0), Y(3.25)), (X(0), Y(0)), (X(7.35), Y(0))], color=GREY, width=1.2)
    c.segment((X(0), Y(12 * 0.21)), (X(7.2), Y(12 * 0.21)), color=TODAY, width=1.4, dash="dashed")
    say(c, X(7.2), Y(12 * 0.21) + 0.28, "a fifth of the height", pos="left", color=TODAY)
    c.path([(X(k / 20), Y(level(k / 20))) for k in range(141)], color=INK, width=1.0)
    for d in range(8):
        for h, colour in ((level(d), SLIP), (0.07 + 0.05 * (d % 2) if d else 0, GREY)):
            c.circle((X(d), Y(h)), 0.1, n=24, color=colour, fill="white", width=1.5)
    say(c, X(1.7), Y(1.55), "with wool: invented points", pos="right", color=SLIP)
    say(c, X(3.0), Y(0.42), "without wool: invented points", pos="right", color=GREY)
    say(c, X(3.5), 0.4, "days", color=GREY)
    say(c, X(0) + 0.15, Y(3) + 0.3, "water in the jar, cm", pos="right", color=GREY)
