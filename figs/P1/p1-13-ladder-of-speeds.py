"""P1, Chapter 13, fig:gas-ladder-of-speeds. Seven speeds on one ruler, each mark ten times the last."""

import math

from _p1_13 import AIR, MARK, tint
from _p1_13_speed import MASS, ROOM, rms

from chb.figlib import FULL, figure

# m/s. Sound: US Standard Atmosphere 1976, Table III, sea level. The way out: NASA, Earth Fact Sheet, 11.186 km/s.
WALK, CAR, SOUND, OUT = 5 / 3.6, 100 / 3.6, 340.29, 11186.0
ABOVE = ((WALK, "a walker", "1.4"), (CAR, "a car", "28"), (SOUND, "sound in air", "340"), (OUT, "out into space", "11,200"))
BELOW = (("CO2", r"$\mathrm{CO_2}$"), ("N2", r"$\mathrm{N_2}$"), ("He", "He"), ("H2", r"$\mathrm{H_2}$"))
assert round(WALK, 1) == 1.4 and round(CAR) == 28


@figure("p1-13-ladder-of-speeds", size=(FULL, 1.75), kind="graph",
        alt="A ruler of speeds from 1 to 20,000 metres per second, on which each long mark is ten times the last. Above "
            "it: a walker at 1.4, a car at 28, sound in air at 340, and the speed that leaves the Earth at 11,200. "
            "Below it the molecules at 25 degrees Celsius: carbon dioxide 411, nitrogen 515, helium 1363 and hydrogen 1921.")
def ladder_of_speeds(c):
    x = lambda v: 5.6 * math.log10(v)
    c.segment((x(1), 0), (x(20000), 0), width=1.2)
    for k in range(5):
        for m in range(1, 10):
            if m * 10 ** k <= 20000:
                c.segment((x(m * 10 ** k), 0), (x(m * 10 ** k), 0.55 if m == 1 else 0.28), width=0.9 if m == 1 else 0.5)
        c.text((x(10 ** k), -0.62), ("1", "10", "100", "1000", "10,000")[k], size="footnotesize")
    c.text((x(20000) + 0.35, 0), "m/s", pos="right")
    for v, name, words in ABOVE:
        c.arrow((x(v), 1.75), (x(v), 0.65), color=MARK, width=1.1)
        c.text((x(v), 2.95), "\\strut " + name, color=MARK)
        c.text((x(v), 2.2), words, size="footnotesize", color=MARK)
    c.polygon([(x(411) - 0.35, -1.35), (x(1921) + 0.35, -1.35), (x(1921) + 0.35, -1.6), (x(411) - 0.35, -1.6)],
              fill=tint(AIR, 0.7), width=0)
    for i, (gas, tex) in enumerate(BELOW):
        v = rms(MASS[gas], ROOM)
        c.arrow((x(v), -2.35), (x(v), -1.2), color=AIR, width=1.1)
        side = -0.4 if i in (0, 2) else 0.4
        c.text((x(v) + side, -2.95), "\\strut " + tex, color=AIR)
        c.text((x(v) + side * 1.25, -3.7), f"{v:.0f}", size="footnotesize", color=AIR)
    c.view(-1.2, x(20000) + 1.6, -4.1, 3.4)
