"""S14, Chapter 10, fig:ice-givers-and-takers. Four molecules with the places that can give an H and those that can take one."""

import numpy as np
from _s14 import LONE, MARK, page, pair
from _s14_06 import flat
from _s14_10 import step, turned

from chb.figlib import FULL, figure

FOUR = (("ammonia", "NH$_3$", 0, (1, 2, 3), 1.75), ("water", "H$_2$O", 0, (1, 2), 4.95), ("fluoride", "HF", 0, (1,), 7.65), ("methanol", "CH$_3$OH", 0, (5,), 10.9))


@figure("s14-10-givers-and-takers", size=(FULL, 2.3), kind="drawing",
        alt="Lewis pictures of four molecules. Ammonia has three filled dots at its H and one ring round a lone pair. Water has two dots and two rings, hydrogen fluoride one dot "
            "and three rings. Methanol has one dot, at the H on its O, and two rings; its three H on carbon have no mark.")
def four(c):
    page(c, FULL, 2.3)
    for name, formula, turn, gives, x in FOUR:
        atoms, bonds, lone = turned(name, turn)
        y = 3.2 if name != "water" else 3.4
        lone = [(i, {55: 40, 125: 140, -18: -20, -90: -110}.get(a, a)) for i, a in lone]
        at = flat(c, (x - (0.45 if name == "fluoride" else 0), y), atoms, bonds, bond=1.05)
        for i in gives:
            j = next(a if b == i else b for a, b, _ in bonds if i in (a, b))
            d = (at[i] - at[j]) / 1.05
            c.circle(at[i] + 0.4 * d, 0.1, fill=MARK, color=MARK, width=0.4)
        for i, a in lone:
            p = np.array(step(at[i], a, 0.44))
            pair(c, p, a, LONE)
            c.circle(p, 0.2, color=LONE, width=1.4)
        c.text((x, 1.35), formula)
        c.text((x, 0.85), f"gives {len(gives)}", size="small", color=MARK)
        c.text((x, 0.42), f"takes {len(lone)}", size="small", color=LONE)
    c.circle((2.6, 5.4), 0.1, fill=MARK, color=MARK, width=0.4)
    c.text((2.85, 5.4), "an H to give", pos="right", gap=0, size="small")
    c.circle((7.2, 5.4), 0.2, color=LONE, width=1.4)
    c.text((7.55, 5.4), "a lone pair to take one", pos="right", gap=0, size="small")
