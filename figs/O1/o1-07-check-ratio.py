"""O1, Chapter 7, fig:hil-check-ratio. Shares over two passes that differ by 3 kJ/mol, at 25, -78 and 100 °C, in this order."""

import math

from _o1_07 import HIGH, LOW, R, page, tint

from chb.figlib import WIDE, figure

PAIRS = (("a", 25), ("b", -78), ("c", 100))


def share(celsius):
    r = math.exp(3 / (R * (celsius + 273.15)))
    return 100 * r / (1 + r)


assert [f"{share(t):.0f}" for _, t in PAIRS] == ["77", "86", "72"]


@figure("o1-07-check-ratio", size=(WIDE, 2.0), kind="graph",
        alt="Three pairs of bars a, b and c, the lower way and the higher way. The shares are 77 and 23 percent in a, 86 and 14 in b, 72 and 28 in c.")
def pairs(c):
    page(c, WIDE, 2.0)
    foot, one = 0.75, 0.04
    c.segment((0.3, foot), (10.5, foot), color="ink", width=0.6)
    for k, (name, t) in enumerate(PAIRS):
        x = 1.0 + 3.3 * k
        for i, (s, ink) in enumerate(((share(t), LOW), (100 - share(t), HIGH))):
            c.path([(x + i, foot), (x + i + 0.9, foot), (x + i + 0.9, foot + one * s), (x + i, foot + one * s)], closed=True, color=ink,
                   width=0.8, fill=tint(ink, 0.6))
            c.text((x + i + 0.45, foot + one * s), f"{s:.0f} \\%", pos="above", gap=2)
        c.text((x + 0.95, foot), name, pos="below", gap=3)
