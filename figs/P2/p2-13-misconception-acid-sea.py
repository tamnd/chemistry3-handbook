"""P2, Chapter 13, fig:sea-misconception-acid-sea. The pH of the sea on a ruler, with both neutral points."""

import math

from _p2_13 import ACID, GAS, MARK, constants, tint, under_air

from chb.figlib import BACK, FULL, figure

K = constants(25, 35)
NEUTRAL = -math.log10(K[4]) / 2                        # as many H+ as OH- in sea water of 25 °C
assert round(NEUTRAL, 1) == 6.6


def ph(uatm):
    return under_air(2305e-6, uatm * 1e-6, K)[0]


assert round(ph(13900), 1) == 6.6 and round(ph(1970), 1) == 7.4 and round(ph(406.5), 2) == 8.04


@figure("p2-13-misconception-acid-sea", size=(FULL, 1.75), kind="graph", aspect="auto",
        alt="A ruler of pH from 6 to 8.5. The part below 6.6 is red and called acid in sea water. Marks: 6.6 neutral in sea water, 7 "
            "neutral in pure water, 7.4 aragonite starts to dissolve, 8.04 the sea in 2023, 8.11 the sea in 1988. Below, "
            "a second scale with the carbon dioxide of the air: 14,000, 5,000, 2,000, 1,000, 407 microatmospheres.")
def misconception_acid_sea(c):
    def x(p):
        return 0.4 + 14.0 * (p - 6.0) / 2.5
    c.path([(x(6), 1.5), (x(NEUTRAL), 1.5), (x(NEUTRAL), 2.1), (x(6), 2.1)], closed=True, color=None, fill=tint(ACID, 0.6), layer=BACK)
    c.path([(x(NEUTRAL), 1.5), (x(8.5), 1.5), (x(8.5), 2.1), (x(NEUTRAL), 2.1)], closed=True, color=None, fill=tint(MARK, 0.75), layer=BACK)
    c.path([(x(6), 1.5), (x(8.5), 1.5), (x(8.5), 2.1), (x(6), 2.1)], closed=True, width=0.9)
    for k in range(26):
        p = 6 + 0.1 * k
        c.segment((x(p), 1.5), (x(p), 1.5 + (0.3 if k % 5 == 0 else 0.16)), width=0.8)
    for p, words, high in ((NEUTRAL, ("neutral", "in sea water"), 2.75), (7.0, ("neutral in", "pure water"), 2.75), (ph(1970), ("aragonite starts", "to dissolve"), 2.75)):
        c.segment((x(p), 1.5), (x(p), 2.45), width=1.1)
        c.text((x(p), high + 0.42), words[0], pos="center")
        c.text((x(p), high), words[1], pos="center")
    for p, words, where in ((8.04, "2023", -1), (8.11, "1988", 1)):
        c.segment((x(p), 1.5), (x(p), 2.45), width=1.8, color=GAS)
        c.text((x(p) + 0.12 * where, 2.75), words, pos="left" if where < 0 else "right", gap=-6, color=GAS)
    c.text((x(8.075), 3.17), "the sea near Hawaii", pos="center", color=GAS)
    c.text((x(6.3), 1.8), "acid", pos="center")
    for p in (6, 6.5, 7, 7.5, 8, 8.5):
        c.text((x(p), 1.42), f"{p:g}", pos="below", gap=1, tick=True)
    c.text((x(6) - 0.1, 0.62), "", pos="left")
    c.segment((x(6), 0.55), (x(8.5), 0.55), color=GAS, width=0.8)
    for q in (40000, 14000, 5000, 2000, 1000, 407):
        c.segment((x(ph(q)), 0.47), (x(ph(q)), 0.63), color=GAS, width=1.0)
        c.text((x(ph(q)), 0.42), f"{q:,}" if q > 9999 else str(q), pos="below", gap=1, color=GAS, tick=True)
    c.text((x(7.25), -0.35), "µatm of carbon dioxide above the water", pos="center", color=GAS)
