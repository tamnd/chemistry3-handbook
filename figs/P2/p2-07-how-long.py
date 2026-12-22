"""P2, Chapter 7, fig:cat-how-long. Half-lives on one line, from the minute with yeast to the peroxide that nothing helps."""

import math

from _p2_07 import PEROXIDE, WATER_EA, YEAST, fraction

from chb.figlib import FULL, figure

YEAR = 3.156e7                                         # s
ALONE = math.log(2) / (4e13 * fraction(WATER_EA))      # s, with the guess of the text for A
assert 0.9e23 < ALONE < 1.4e23 and 2.5e15 < ALONE / YEAR < 4.5e15
MARKS = ((math.log10(20), "peroxide,", "with yeast", YEAST), (math.log10(1800), "cane sugar,", "with invertase", YEAST),
         (math.log10(440 * YEAR), "cane sugar", "in clean water", PEROXIDE), (math.log10(ALONE), "peroxide", "that nothing helps", PEROXIDE))
TICKS = ((0, "1 s"), (math.log10(86400), "1 day"), (math.log10(YEAR), "1 year"), (math.log10(1e3 * YEAR), "1000 years"),
         (math.log10(1e9 * YEAR), r"$10^9$ years"), (math.log10(1e15 * YEAR), r"$10^{15}$ years"))


@figure("p2-07-how-long", size=(FULL, 1.45), kind="graph",
        alt="A line of times with equal steps for equal factors. Peroxide with yeast is at about 20 seconds, cane sugar with invertase at half an "
            "hour, cane sugar in clean water at 440 years, and peroxide that nothing helps at 3 times ten to the 15 years.")
def how_long(c):
    c.segment((-0.6, 0), (24.4, 0), width=1.0)
    for x, words in TICKS:
        c.segment((x, -0.18), (x, 0.18), width=0.8)
        c.text((x, -0.2), words, pos="below", gap=4)
    for i, (x, one, two, colour) in enumerate(MARKS):
        c.point((x, 0), color=colour, r=3.0)
        if i == 1:                                     # this one stands below, or it would touch its neighbour
            c.segment((x, -0.25), (x, -1.55), color=colour, width=0.7)
            c.text((x, -1.95), f"{one} {two}", pos="center", color=colour)
            continue
        c.text((x, 1.55), one, pos="center", color=colour)
        c.text((x, 0.85), two, pos="center", color=colour)
