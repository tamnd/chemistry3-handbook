"""E1, Chapter 5, fig:tea-three-views. A cup of coffee by eye, as particles, and in formulas."""

import random

from _e1_05 import BROWN, CAFFEINE, COFFEE, CREMA, HYDRO, mug, rings, sketch, tint

from chb.figlib import BACK, FULL, figure, molecules
from chb.figlib import chem as ch

MOL = molecules.structure("structures/caffeine.yaml")
assert MOL.formula == "C8H10N4O2"


@figure("e1-05-coffee-in-three-views", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views. What you see: a cup of dark coffee. What the particles do: two violet shapes of caffeine, three brown ones of a brown molecule, a blue ion and "
            "small pale balls lie among each other. What the symbols say: the drawing of caffeine, C8H10N4O2, and under it chlorogenic acid, C16H18O9.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    mug(see, 4.7, 1.5, 4.6, 4.8, 0.84, COFFEE)
    for x in (3.6, 4.7, 5.8):
        see.path([(x, 6.8), (x + 0.25, 7.2), (x - 0.2, 7.7), (x + 0.1, 8.2)], color="muted", width=0.9)
    do.path([(0, 0), (10, 0), (10, 9), (0, 9)], closed=True, color=None, fill=tint(CREMA, 0.86), layer=BACK)
    for x, y in ((2.6, 7.0), (7.1, 2.4)):
        do.rounded_rect(x - 1.5, y - 0.62, x + 1.5, y + 0.62, 0.3, color=CAFFEINE, width=1.0, fill=tint(CAFFEINE, 0.75))
        do.text((x, y), "caffeine", size="footnotesize")
    for p, a in (((7.0, 6.7), 20), ((2.7, 3.9), -25), ((7.4, 4.7), 5)):
        rings(do, p, 0.42, a, BROWN)
    for x, y in ((4.9, 5.4), (3.4, 1.6)):
        do.circle((x, y), 0.55, color=HYDRO, width=0.9, fill=tint(HYDRO, 0.75))
        do.label((x, y), r"\mathrm{K^+}", pos="center", size="footnotesize")
    dice = random.Random(2)
    for x, y in ((4.8, 8.0), (1.0, 5.6), (8.9, 3.2), (4.9, 3.1), (1.1, 2.4), (9.0, 8.1), (5.2, 0.9)):
        do.circle((x + 0.1 * dice.random(), y), 0.3, color=CREMA, width=0.9, fill="#F1DDB9")
    sketch(symbols, MOL, (5, 6.75), 1.0)
    symbols.text((5, 3.55), "caffeine", size="footnotesize")
    symbols.label((5, 2.65), r"\mathrm{C_8H_{10}N_4O_2}", pos="center")
    symbols.text((5, 1.55), "chlorogenic acid", size="footnotesize")
    symbols.label((5, 0.65), r"\mathrm{C_{16}H_{18}O_9}", pos="center")
