"""P7, Chapter 7, fig:btv-volts-in-a-row. The voltage at rest and what takes parts of it."""

from _p7 import ANION, METAL, OXIDIZED, STRUT, page, tint

from chb.figlib import FULL, figure

REST, SLOW, LIQUID = 1.10, 0.35, 0.10
SCALE = 11.0                                                               # cm for one volt
assert round(REST - SLOW - LIQUID, 2) == 0.65


@figure("p7-07-volts-in-a-row", size=(FULL, 1.9), kind="graph",
        alt="Two bars of the same length. The upper one is the voltage at rest, 1.10 volts. The lower one is cut into three parts: what the meter shows, "
            "with a question mark, then 0.10 volts for the liquid and 0.35 volts for the slow electrode. The numbers are invented.")
def volts(c):
    page(c, FULL, 1.9)
    x0 = 0.6

    def bar(a, b, y, colour, words):
        c.path([(x0 + SCALE * a, y), (x0 + SCALE * b, y), (x0 + SCALE * b, y + 0.8), (x0 + SCALE * a, y + 0.8)], closed=True, width=0.8,
               fill=tint(colour, 0.8))
        c.text((x0 + SCALE * (a + b) / 2, y + 0.4), STRUT + words, pos="center")
    bar(0, REST, 3.4, METAL, "at rest: 1.10 V")
    left = REST - SLOW - LIQUID
    bar(0, left, 1.5, METAL, "the meter shows: ?")
    bar(left, left + LIQUID, 1.5, ANION, "0.10")
    bar(left + LIQUID, REST, 1.5, OXIDIZED, "0.35 V")
    c.text((x0 + SCALE * (left + LIQUID / 2), 1.4), STRUT + "liquid", pos="below", gap=0)
    c.text((x0 + SCALE * (REST - SLOW / 2), 1.4), STRUT + "slow electrode", pos="below", gap=0)
    c.text((x0 + SCALE * left / 2, 1.4), STRUT + "invented numbers", pos="below", gap=0)
    for x in (0, REST):
        c.segment((x0 + SCALE * x, 2.3), (x0 + SCALE * x, 3.4), dash="dotted", width=0.8)
