"""F2, Chapter 11, fig:air-fast-and-slow. How long the oxygen of the air needs, on a line where each step is ten times longer.

The five minutes are the limit of Regulation (EC) No 1272/2008, 2.9.1 and 2.10.1. Hours to days are its words in 2.11.1.1; drawn from 2 hours to 5 days. The apple is the
film of fig:air-apple. The steel sheet is 1 mm thick, bare on both sides, and loses 25 to 50 thousandths of a millimetre in a year on each side.
"""

import math

from _f2_11 import GOOD, HOT, OIL, STEEL, tint

from chb.figlib import FULL, figure

MIN, HOUR, DAY = 60, 3600, 86400
YEAR = 365.25 * DAY
STEEL_YEARS = (1 / (2 * 0.050), 1 / (2 * 0.025))
assert [round(t) for t in STEEL_YEARS] == [10, 20]
ROWS = [("a substance that lights itself in air", 1, 5 * MIN, HOT), ("a cut apple turns brown", 5 * MIN, 60 * MIN, GOOD), ("a large heap that heats itself", 2 * HOUR, 5 * DAY, OIL),
        ("a steel sheet of 1 mm rusts through", STEEL_YEARS[0] * YEAR, STEEL_YEARS[1] * YEAR, STEEL)]
TICKS = [(1, "1 s"), (MIN, "1 min"), (HOUR, "1 h"), (DAY, "1 day"), (YEAR, "1 year"), (10 * YEAR, "10 years")]


def x(t):
    return 0.6 + 1.45 * math.log10(t)


@figure("f2-11-fast-and-slow-with-air", size=(FULL, 2.35), kind="graph",
        alt="A line of time from one second to more than ten years, each step ten times longer. A substance that lights itself in air: less than five minutes. A cut apple turns brown: "
            "five minutes to an hour. A large heap that heats itself: hours to days. A steel sheet of one millimetre rusts through: ten to twenty years.")
def time(c):
    c.view(0, 13.4, 0, 5.95)
    c.segment((x(1), 0.95), (x(30 * YEAR), 0.95), width=1.0, arrow="->")
    for t, words in TICKS:
        c.segment((x(t), 0.95), (x(t), 0.78), width=0.8)
        c.segment((x(t), 0.95), (x(t), 5.7), color="light", width=0.5)
        c.text((x(t), 0.42), r"\strut " + words, gap=0, size="small")
    for i, (words, a, b, colour) in enumerate(ROWS):
        y = 5.0 - 1.15 * i
        c.polygon([(x(a), y - 0.24), (x(b), y - 0.24), (x(b), y + 0.24), (x(a), y + 0.24)], fill=tint(colour, 0.35), color=colour, width=0.9)
        side = i < 2
        c.text((x(b) if side else x(a), y), words, pos="right" if side else "left", gap=5)
