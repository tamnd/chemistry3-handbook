"""P1, Chapter 2, fig:mol-how-long-to-count. All people count together, one thing in each second."""

import math

from _p1_02 import MARK, NA

from chb.figlib import FULL, figure

PEOPLE = 8.2e9                                    # United Nations, 2024
YEAR = 365.25 * 86400
TIMES = (("one second", 1, 1), ("one day", 86400, 1), ("one year", YEAR, 1), ("80 years", 80 * YEAR, 1.9),
         ("the 2026 years since the year 1", 2026 * YEAR, 3.1))
MOLE_YEARS = NA / PEOPLE / YEAR
assert round(MOLE_YEARS / 1e6, 1) == 2.3
assert 0.0008 < 2026 / MOLE_YEARS < 0.0009        # less than a thousandth of a mole


@figure("p1-02-how-long-to-count", size=(FULL, 1.75), kind="graph",
        alt="A ruler of numbers from ten to the 10 to ten to the 24, each step a factor of ten. All people together, "
            "one thing in each second, reach 8 times ten to the 9 in a second, 7 times ten to the 14 in a day, 3 times "
            "ten to the 17 in a year, 2 times ten to the 19 in 80 years, 5 times ten to the 20 in 2026 years, and one "
            "mole after 2.3 million years.")
def how_long(c):
    c.arrow((9.4, 0), (25.0, 0), width=0.9)
    for e in range(10, 25, 2):
        c.segment((e, 0), (e, -0.2), width=0.7)
        c.label((e, -0.6), f"10^{{{e}}}", pos="center", tick=True)
    c.text((17.2, -1.3), "things counted by all people together")
    for words, seconds, h in TIMES:
        x = math.log10(PEOPLE * seconds)
        c.segment((x, 0), (x, h - 0.35), color="muted", width=0.7)
        c.point((x, 0))
        c.text((x, h), words)
    x = math.log10(NA)
    c.segment((x, 0), (x, 0.65), color=MARK, width=1.0)
    c.point((x, 0), color=MARK)
    c.text((x, 1.55), "one mole:", color=MARK)
    c.text((x, 1.0), "2.3 million years", color=MARK)
