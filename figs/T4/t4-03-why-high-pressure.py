"""T4, Chapter 3, Section 2. Press the feed or press the product: the least work for one mole of methane."""

import math

from _t4_03 import ENERGY, FULL, MASS, figure, page, panel, rect, reformer, says, tint, words

H = 2.7
RT = 8.314462618 * 298.15 / 1000
PRESS = RT * math.log(25)                                   # kJ for one mole of an ideal gas from 1 to 25 bar at 25 °C
PUMP = 3 * 18.0e-6 * 24e5 / 1000                            # kJ for three moles of water as a liquid


@figure("t4-03-why-high-pressure", size=(FULL, H), kind="drawing",
        alt="Two ways to a gas at 25 bar, with the least work for one mole of methane. Press first: one mole of methane takes 8 kilojoules, and three moles of liquid water take a tenth of a kilojoule. Press later: four moles of hydrogen take 32 kilojoules. But at 25 bar 87 percent of the methane reacts, and at 1 bar nearly all.")
def way(c):
    page(c, FULL, H)
    assert round(PRESS, 1) == 8.0 and round(PUMP, 2) == 0.13 and round(4 * PRESS) == 32
    for k, (title, rows, share) in enumerate((("press the feed", (("1 mol methane", PRESS), ("3 mol liquid water", PUMP)), 100 * reformer(850, 25, 3)[0]),
                                              ("press the hydrogen later", (("4 mol hydrogen", 4 * PRESS),), 100 * reformer(850, 1, 3)[0]))):
        x = 0.1 + 6.75 * k
        panel(c, x, 0.6, x + 6.5, 6.75, title)
        y = 5.6
        for name, work in rows:
            words(c, x + 0.25, y, name, pos="right")
            rect(c, x + 0.25, y - 0.75, x + 0.25 + 0.15 * work, y - 0.3, colour=ENERGY, fill=tint(ENERGY, 0.6))
            words(c, x + 0.4 + 0.15 * work, y - 0.52, f"{work:.0f} kJ" if work > 1 else f"{work:.1f} kJ", pos="right", colour=ENERGY)
            y -= 1.25
        words(c, x + 0.25, 2.4, "methane that reacts at 850 °C", pos="right")
        rect(c, x + 0.25, 1.65, x + 0.25 + 0.045 * share, 2.1, colour=MASS, fill=tint(MASS, 0.5))
        words(c, x + 0.4 + 0.045 * share, 1.87, f"{share:.0f} percent" if k == 0 else "nearly all", pos="right", colour=MASS)
        words(c, x + 3.25, 1.05, "harms the share, spares the work" if k == 0 else "helps the share, costs the work")
    says(c, 13.3, 0.25, "computed: least work at 25 °C, equilibrium")
