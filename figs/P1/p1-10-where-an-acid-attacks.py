"""P1, Chapter 10, fig:lew-where-an-acid-attacks. The empty hydrogen ion goes to a lone pair: three molecules, and one with none."""

import numpy as np
from _p1_10 import AMMONIA, CH2O, MARK, WATER, Dots, draw

from chb.figlib import FULL, figure

METHANE = Dots([("C", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0), ("H", 0, 1)], {(0, k): 1 for k in (1, 2, 3, 4)})
assert METHANE.lone == [0] * 5


def bent(c, p, q, up):
    p, q = np.array(p, float), np.array(q, float)
    c.path([(1 - t) ** 2 * p + 2 * t * (1 - t) * (np.add((p + q) / 2, up)) + t * t * q for t in np.linspace(0, 1, 25)], color=MARK, width=1.2, arrow="->")


@figure("p1-10-where-an-acid-attacks", size=(FULL, 2.2), panels=4, kind="structure",
        alt="Ammonia, water and formaldehyde, each with a hydrogen ion beside it and a curved arrow from a lone pair to the ion: at "
            "nitrogen, at oxygen and at oxygen. The fourth molecule, methane, has no lone pair and no arrow.")
def acid(*panels):
    for c, d, w in zip(panels, (AMMONIA, WATER, CH2O, METHANE), ("ammonia", "water", "formaldehyde", "methane"), strict=True):
        c.caption = w
        c.view(-1.4, 1.35, -1.3, 1.7)
        o = 1 if d is CH2O else 0
        at = draw(c, d, (-0.3, -0.35) if d is CH2O else (-0.3, 0), bond=0.8, light=() if d is METHANE else (o,),
                  angles={0: [90]} if d is AMMONIA else {0: [50, 130]} if d is WATER else {1: [35, 145]} if d is CH2O else None)
        ion = (0.95, 1.45)
        c.label(ion, r"\mathrm{H^+}", pos="center")
        if d is METHANE:
            continue
        side = 90 if d is AMMONIA else 50 if d is WATER else 35
        s = at[o] + 0.38 * np.array([np.cos(np.radians(side)), np.sin(np.radians(side))])
        bent(c, s, (0.68, 1.45) if d is AMMONIA else (0.95, 1.2), (-0.1, 0.5) if d is AMMONIA else (0.45, -0.1))
