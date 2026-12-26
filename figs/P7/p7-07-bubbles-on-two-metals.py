"""P7, Chapter 7, fig:btv-bubbles-on-two-metals. Hydrogen on platinum and on lead at one potential."""

import random

from _p7 import METAL, STRUT, liquid, page, plate, vessel
from _p7_07 import LADDER, TAFEL

from chb.figlib import FULL, MARK, figure

TABLE = dict(LADDER)
CURRENT = {name: 1000 * 10 ** (TABLE[name] + 120 / TAFEL) for name in ("platinum", "lead")}        # mA/cm^2
assert round(CURRENT["platinum"]) == 8 and 0.9e-8 < CURRENT["lead"] < 1.1e-8


@figure("p7-07-bubbles-on-two-metals", size=(FULL, 2.6), kind="drawing",
        alt="Two glasses with the same acid and one metal wire in each, both at minus 0.12 volts. On platinum many bubbles rise, and the current is about 8 "
            "milliamperes for each square centimetre. On lead nothing is to be seen, and the current is ten to the power of minus 8 milliamperes.")
def bubbles(c):
    page(c, FULL, 2.6)
    dice = random.Random(7)
    for k, (name, words) in enumerate((("platinum", "8 mA/cm²"), ("lead", "$10^{-8}$ mA/cm²"))):
        x0 = 0.9 + 6.6 * k
        liquid(c, x0, 1.2, x0 + 5.0, 5.0)
        plate(c, x0 + 2.35, 1.9, x0 + 2.65, 6.0, METAL)
        vessel(c, x0, 1.2, x0 + 5.0, 5.6)
        c.text((x0 + 2.85, 5.9), STRUT + r"\textbf{" + name + "}", pos="right", gap=0)
        c.text((x0 + 2.5, 0.65), STRUT + words, pos="center")
        if name == "platinum":
            for _ in range(46):
                y = dice.uniform(2.0, 4.8)
                side = dice.choice((-1, 1))
                away = 0.27 + dice.uniform(0, 0.12 + 0.33 * (y - 1.9))
                c.circle((x0 + 2.5 + side * away, y), dice.uniform(0.05, 0.11), color="ink", width=0.6, fill="white", layer=MARK)
