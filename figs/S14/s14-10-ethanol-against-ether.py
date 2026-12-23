"""S14, Chapter 10, fig:ice-ethanol-against-ether. Two molecules with the same atoms, of which one can give an H."""

import numpy as np
from _s14 import LONE, MARK, page, pair
from _s14_06 import flat
from _s14_10 import celsius, deg, step, turned

from chb.figlib import FULL, figure

assert deg(celsius("ethanol")) == "79 °C" and round(celsius("ethanol") - celsius("dimethyl ether")) == 103


@figure("s14-10-ethanol-against-ether", size=(FULL, 2.4), kind="drawing",
        alt="Lewis pictures of two molecules with the formula C2H6O. In ethanol the O stands at the end between C and H; the H has a filled dot and the two lone pairs have rings. In "
            "dimethyl ether the O stands between two C and has two rings, and no H has a dot. They boil at 79 and at -25 °C.")
def both(c):
    page(c, FULL, 2.4)
    for part, x0, name, at, words, foot in (("(a)", 0.3, "ethanol", (3.3, 3.1), "ethanol", f"gives 1, takes 2, boils at {deg(celsius('ethanol'))}"),
                                            ("(b)", 7.0, "ether", (10.0, 3.1), "dimethyl ether", f"gives 0, takes 2, boils at {deg(celsius('dimethyl ether'))}")):
        c.text((x0, 5.7), part, pos="right", gap=0)
        atoms, bonds, lone = turned(name)
        lone = [(i, {-18: -20, -90: -110}.get(a, a)) for i, a in lone]
        place = flat(c, at, atoms, bonds, bond=1.05)
        for i, a in lone:
            p = np.array(step(place[i], a, 0.44))
            pair(c, p, a, LONE)
            c.circle(p, 0.2, color=LONE, width=1.4)
        if name == "ethanol":
            d = (place[3] - place[2]) / 1.05
            c.circle(place[3] + 0.4 * d, 0.1, fill=MARK, color=MARK, width=0.4)
        m = at[0]
        c.text((m, 5.2), words)
        c.text((m, 0.95), foot, size="small")
    c.circle((3.3, 0.35), 0.1, fill=MARK, color=MARK, width=0.4)
    c.text((3.5, 0.35), "an H to give", pos="right", gap=0, size="small")
    c.circle((7.4, 0.35), 0.2, color=LONE, width=1.4)
    c.text((7.7, 0.35), "a lone pair to take one", pos="right", gap=0, size="small")
