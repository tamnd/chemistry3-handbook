"""P3, Chapter 2, fig:acc-paddle. The account of one fall in the machine of Joule (joule1850)."""

from _p3 import STRUT, WORK, page, tint
from _p3_02 import HOT, WATER, bars, weight

from chb.figlib import FULL, figure

W, H = FULL, 2.6
WORK_1 = 26.32 * 9.81 * 1.6                  # J: the two pieces of lead sink by 1.60 m
RISE = WORK_1 / (6316 * 4.186)
assert round(WORK_1) == 413 and round(RISE, 3) == 0.016


@figure("p3-02-paddle-in-water", size=(W, H), kind="drawing",
        alt="Left: 26.3 kilograms of lead sink by 1.6 metres and turn a paddle in a pot of water. Right: two bars of equal height. The lead has lost 413 joules, and the water has gained 413 joules. The water "
            "is 0.016 kelvin warmer.")
def one_fall(c):
    page(c, W, H)
    c.polygon([(3.6, 0.9), (6.4, 0.9), (6.4, 2.9), (3.6, 2.9)], fill=tint(WATER, 0.72), color=None)
    c.path([(3.6, 3.3), (3.6, 0.9), (6.4, 0.9), (6.4, 3.3)], color="ink", width=1.6)
    c.segment((5.0, 1.15), (5.0, 5.35), color="ink", width=2.0)
    for z in (1.45, 2.25):
        c.polygon([(4.15, z - 0.16), (5.85, z - 0.16), (5.85, z + 0.16), (4.15, z + 0.16)], fill=tint("#A16207", 0.45), color="#A16207", width=0.9)
    c.polygon([(4.7, 4.65), (5.3, 4.65), (5.3, 5.25), (4.7, 5.25)], fill=tint("#B7791F", 0.5), color="#B7791F", width=0.9)
    c.path([(4.7, 5.0), (1.6, 5.0)], color="ink", width=1.0)
    c.circle((1.6, 4.7), 0.3, color="ink", width=1.1, fill="white")
    c.segment((1.3, 4.7), (1.3, 1.75), color="ink", width=1.0)
    c.polygon([(0.65, 3.4), (1.95, 3.4), (1.95, 4.1), (0.65, 4.1)], fill="white", color="muted", width=0.8, dash="dashed")
    weight(c, 1.3, 1.05, 1.5, 0.75, "26.3 kg")
    c.arrow((2.25, 3.75), (2.25, 1.4), color=WORK, width=1.6)
    c.text((2.4, 2.55), STRUT + "1.6 m", pos="right", gap=0, color=WORK)
    c.segment((0.3, 0.98), (2.6, 0.98), color="ink", width=1.0)
    c.text((5.0, 0.5), STRUT + "6.3 kg of water", color=WATER)
    c.text((5.0, 3.65), STRUT + "+0.016 K", color=HOT, pos="right", gap=6)
    bars(c, 8.6, 3.35, 1.35, (-WORK_1, WORK_1), (WORK, HOT), 1.75 / WORK_1, ("$-413$ J", "$+413$ J"))
    c.text((9.28, 3.6), STRUT + "lead", color=WORK)
    c.text((11.3, 3.1), STRUT + "water", color=HOT)
    c.text((10.3, 0.5), STRUT + "nothing is left over", color="mutedtext")
