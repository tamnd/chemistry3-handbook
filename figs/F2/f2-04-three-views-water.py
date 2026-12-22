"""F2, Chapter 4, fig:wei-three-views. The volume of a pipette in three views: the balance, the molecules, the sum."""

import random

from _f2_04 import WATER, scale, tint
from _f2_04_judge import volume, water

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert round(volume(24.93, 22), 2) == 25.01 and round(24.93 / water(22), 2) == 24.99


@figure("f2-04-three-views-water", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of one test. What you see: a glass of water on a balance that shows 24.93 grams. What the particles do: water molecules, close "
            "together, each with the same mass. What the symbols say: volume is mass divided by density, 24.93 grams divided by 0.99777 grams per "
            "millilitre, and with the push of the air 25.01 millilitres.")
def three_views_water(see, do, symbols):
    ch.three_views(see, do, symbols, 8.4)
    top = scale(see, 5, 0.7, "24.93 g", w=7.2, h=2.0)
    see.polygon([(3, top), (7, top), (7, top + 1.6), (3, top + 1.6)], fill=tint(WATER, 0.6), color=None)
    see.segment((3, top + 1.6), (7, top + 1.6), color=WATER, width=0.9)
    see.path([(3, top + 4), (3, top), (7, top), (7, top + 4)], width=1.1)
    r = random.Random(5)
    for i in range(9):
        for k in range(8):
            x, y = 0.75 + 1.06 * i + (0.5 if k % 2 else 0) - 0.12, 0.65 + 1.0 * k
            if x < 9.6:
                ch.molecule(do, (x + r.uniform(-0.09, 0.09), y + r.uniform(-0.09, 0.09)), "H2O", r=0.42, turn=r.uniform(0, 360), show="none")
    for y, words in ((7.0, "volume = mass / density"), (5.2, "24.93 g / (0.99777 g/mL)"), (3.9, "= 24.99 mL"), (2.2, "with the push of the air"), (1.0, "25.01 mL")):
        symbols.text((5, y), words, gap=0, size="small", color=WATER if y == 1.0 else "ink")
