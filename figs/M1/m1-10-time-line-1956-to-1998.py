"""M1, Chapter 10: time line 1956 to 1998."""

from _m1_10 import ONE, RADICAL, arrow, dot, lines, page, words

from chb.figlib import FULL, figure


H = 2.0


@figure("m1-10-time-line-1956-to-1998", size=(FULL, H), aspect="auto", kind="story",
        alt="A line of years from 1930 to 2000. Marks at 1936, a guess of Ziegler, at 1956, the living chains of Szwarc, at 1993 the nitroxide cap, at 1995 the halogen and a metal, and at 1998 the "
            "relay with sulfur. An arrow of 37 years runs from 1956 to 1993.")
def years(c):
    page(c, FULL, H)

    def at(year):
        return 0.7 + (year - 1930) * 0.165
    y = 1.35
    arrow(c, (0.3, y), (13.1, y), width=1.3)
    for t in range(1930, 2001, 10):
        c.segment((at(t), y - 0.12), (at(t), y), color="ink", width=0.9)
        words(c, at(t), y - 0.45, str(t), "mutedtext")
    for t, high, what in ((1936, 2.75, ("Ziegler guesses that", "nothing ends the growth")), (1956, 2.75, ("Szwarc: living", "chains, with proof"))):
        c.segment((at(t), y), (at(t), high - 0.45), color=ONE, width=1.0)
        lines(c, at(t), high, what, "ink" if t == 1936 else ONE)
        dot(c, (at(t), y))
    for t, high, what in ((1993, 4.55, "1993: nitroxide"), (1995, 3.95, "1995: halogen and metal"), (1998, 3.35, "1998: relay with sulfur")):
        c.segment((at(t), y), (at(t), high - 0.05), color=RADICAL, width=1.0)
        words(c, at(t) - 0.1, high, what, RADICAL, "left")
        dot(c, (at(t), y), colour=RADICAL)
    c.path([(at(1956) + 0.15, 1.85), (at(1993) - 0.15, 1.85)], color="muted", width=0.9, arrow="<->")
    words(c, (at(1956) + at(1993)) / 2 + 0.9, 2.2, "37 years", "mutedtext")
