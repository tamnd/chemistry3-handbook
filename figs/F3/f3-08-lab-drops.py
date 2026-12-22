"""F3, Chapter 8, fig:two-lab-drops. The syringe over the cup, and the two halves of one pair on a line of time."""

import math

from _f3_08 import AIR, MADE, tint

from chb.figlib import BACK, FULL, figure

R = 0.75                                               # the radius of the barrel, in cm; the left part has one scale
CM = 1 / (math.pi * R * R)                             # the length of 1 mL in the barrel, in cm
assert abs(10 * CM - 5.66) < 0.005
DROP = (3 * 0.055 / (4 * math.pi)) ** (1 / 3)          # the radius of a drop of 0.055 g, in cm
assert 0.23 < DROP < 0.24
SLOW, FAST = [60 * (k + 0.5) / 20 for k in range(20)], [10 * (k + 0.5) / 20 for k in range(20)]


@figure("f3-08-lab-drops", size=(FULL, 2.6), kind="apparatus",
        alt="Left: a syringe points down into a cup on a scale, with one drop at its tip and one that falls. Right: two lines of "
            "time of 60 seconds. On the first, twenty drops are spread over the whole minute. On the second, twenty drops fall in "
            "the first ten seconds, and then comes a wait.")
def lab_drops(c):
    c.segment((0, 0), (39, 0), color="muted", width=0.8, layer=BACK)
    c.path([(0.5, 0), (12.5, 0), (12.5, 2.2), (0.5, 2.2)], closed=True, width=1.0, fill=tint("muted", 0.8))
    c.path([(3.7, 0.45), (9.3, 0.45), (9.3, 1.8), (3.7, 1.8)], closed=True, width=0.6, fill="white")
    c.text((6.5, 1.12), "0.00 g", pos="center")
    c.segment((1.5, 2.55), (11.5, 2.55), width=2.0)
    c.polygon([(3.55, 2.7), (9.45, 2.7), (9.53, 3.35), (3.47, 3.35)], color=None, fill=tint(AIR, 0.6))
    c.path([(2.8, 9.7), (3.6, 2.7), (9.4, 2.7), (10.2, 9.7)], width=1.0)
    x, y, long = 6.5, 9.3, 11.5 * CM
    v = 8 * CM
    c.polygon([(x - R, y), (x + R, y), (x + R, y + v), (x - R, y + v)], color=None, fill=tint(AIR, 0.6))
    c.polygon([(x - 0.2, y), (x + 0.2, y), (x + 0.2, y - 0.9), (x - 0.2, y - 0.9)], color=None, fill=tint(AIR, 0.6))
    c.polygon([(x - R, y + v), (x + R, y + v), (x + R, y + v + 0.45), (x - R, y + v + 0.45)], color=None, fill="muted")
    c.polygon([(x - 0.22, y + v + 0.45), (x + 0.22, y + v + 0.45), (x + 0.22, y + v + 5.6), (x - 0.22, y + v + 5.6)], width=0.7, fill="white")
    c.segment((x - 0.9, y + v + 5.6), (x + 0.9, y + v + 5.6), width=1.8)
    c.path([(x - R, y + long), (x - R, y), (x - 0.2, y), (x - 0.2, y - 0.9), (x + 0.2, y - 0.9), (x + 0.2, y), (x + R, y), (x + R, y + long)], width=1.0)
    c.segment((x - 1.3, y + long), (x + 1.3, y + long), width=1.4)
    for k in range(11):
        c.segment((x + R, y + k * CM), (x + R - (0.6 if k % 5 == 0 else 0.35), y + k * CM), width=0.6)
    c.circle((x, y - 0.9 - DROP), DROP, width=0.7, fill=tint(AIR, 0.6))
    c.circle((x, 5.6), DROP, width=0.7, fill=tint(AIR, 0.6))

    def at(s, h):
        return (16.0 + 22.0 * s / 60, h)

    for h, drops, colour, words in ((13.6, SLOW, MADE, "slow: 20 drops in 60 s"), (7.4, FAST, AIR, "fast: 20 drops in 10 s, then wait")):
        c.text(at(0, h + 2.1), words, pos="right", gap=0, color=colour)
        c.segment(at(0, h), at(60, h), width=0.8)
        for s in drops:
            c.segment(at(s, h), at(s, h + 1.0), color=colour, width=1.1)
        for s in (0, 10, 20, 30, 40, 50, 60):
            c.segment(at(s, h), at(s, h - 0.3), width=0.7)
            c.text(at(s, h - 0.3), str(s), pos="below", gap=2)
        c.arrow(at(60, h + 2.4), at(60, h + 0.3), width=1.0)
        c.text(at(60, h + 2.4), "read", pos="above", gap=1)
    c.text(at(30, 4.5), "time, s", pos="center")
