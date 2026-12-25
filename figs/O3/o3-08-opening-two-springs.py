"""O3, Chapter 8, fig:kie-opening. Two equal springs, a light ball and a ball twice as heavy, and a hill with a question."""

from _o3_08 import FULL, HEAVY, LIGHT, both, figure, page, road, say, spring, tint
def one(c, y, words, r, colour, mass):
    c.segment((0.9, y - 0.75), (0.9, y + 0.75), color="ink", width=2.0)
    spring(c, 0.9, 4.6, y, turns=9, high=0.2)
    c.circle((4.6 + r, y), r, fill=tint(colour, 0.7), color=colour, width=1.2)
    say(c, 4.6 + r, y, mass)
    c.arrow((4.6 + r - 0.7, y + r + 0.28), (4.6 + r + 0.7, y + r + 0.28), color="mutedtext", width=0.9, both=True)
    say(c, 6.5, y, words, pos="right")


@figure("o3-08-opening-two-springs", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="On the left two equal springs on a wall, one with a ball of mass 1 and one with a larger ball of mass 2. Both can swing. On the "
            "right a hill with a valley before it. At its foot stand the two balls with a question mark.")
def opening(c):
    page(c, FULL, 2.3)
    one(c, 4.35, "light ball", 0.33, LIGHT, "1")
    one(c, 1.45, "twice as heavy", 0.42, HEAVY, "2")
    road(c, [(9.4, 1.5), (11.4, 4.4), (13.2, 0.8)], width=1.5, ends=0.0)
    c.circle((9.35, 1.95), 0.3, fill=tint(LIGHT, 0.7), color=LIGHT, width=1.1)
    c.circle((9.95, 2.45), 0.38, fill=tint(HEAVY, 0.7), color=HEAVY, width=1.1)
    say(c, 11.4, 5.0, "Who is over first?")
