"""F4, Chapter 7, fig:arr-five-bond-mistake. One arrow would give a carbon atom five bonds; the second arrow mends it."""

import numpy as np

from _f4_arrows import WRONG, arrow, put
from _f4_tags import cross, hook, page

from chb.figlib import FULL, figure, molecules
from chb.mechanism import Mechanism, State

H = 2.6


@figure("f4-07-five-bond-mistake", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above, wrong: one arrow from the hydroxide ion to the carbon atom of chloromethane, and a product whose carbon atom has "
            "five bonds, to three hydrogen atoms, oxygen and chlorine: 10 electrons. Below, right: a second arrow takes the pair "
            "of the bond to chlorine away, and methanol and a chloride ion are there, with 8 electrons at the carbon atom.")
def five_bond_mistake(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/hydroxide-and-chloromethane.yaml")
    first = m.states[0]
    one = Mechanism(m.id, m.name, [State(first.mol, first.index, first.arrows[:1])])
    c.segment((0.2, 3.05), (13.2, 3.05), color="light", width=0.8)
    for y, good in ((4.95, False), (1.55, True)):
        d, _ = put(c, m if good else one, 1, 0.8, y, bond=1.05, letters=(3,))
        (hook if good else cross)(c, 0.3, y)
        arrow(c, "one-way", (d.box[2] + 0.35, y), 0.9)
        x = d.box[2] + 1.5
        if good:
            put(c, m, 2, x, y, bond=1.05, letters=(3,))
            c.text((x + 2.45, y - 0.75), "8 electrons at C", color="accent")
        else:
            p = np.array([x + 2.1, y])
            for q, sym, side in (((-0.95, 0), "O", ""), ((0.95, 0), "Cl", ""), ((0, 0.85), "H", ""), ((-0.62, -0.72), "H", ""),
                                 ((0.62, -0.72), "H", "")):
                q = np.array(q)
                u = q / np.hypot(*q)
                c.segment(p + 0.2 * u, p + q - (0.26 if sym == "Cl" else 0.2) * u, color=WRONG, width=1.2)
                molecules._letters(c, p + q, sym)
            molecules._letters(c, p, "C")
            c.segment(p + [-1.15, 0], p + [-1.7, 0], width=0.8)
            molecules._letters(c, p + [-1.9, 0], "H")
            c.text((x + 3.35, y - 1.15), "10 electrons at C", color=WRONG)
