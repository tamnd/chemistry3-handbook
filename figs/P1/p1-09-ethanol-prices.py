"""P1, Chapter 9, fig:bon-ethanol-prices. The molecule of ethanol with the mean energy of each bond written on it."""

import numpy as np

from chb.figlib import WIDE, figure, molecules

ETHANOL = molecules.structure("structures/ethanol.yaml")
PRICE = {"CC": 330.8, "CH": 415.8, "CO": 327.4, "HO": 463.5}      # kJ/mol, the table of section 9.2


@figure("p1-09-ethanol-prices", size=(WIDE, 1.9), kind="structure",
        alt="The Lewis structure of ethanol. A number stands beside each bond: 330.8 at the bond between the two carbon "
            "atoms, 415.8 at each of the five bonds from carbon to hydrogen, 327.4 at the bond from carbon to oxygen and "
            "463.5 at the bond from oxygen to hydrogen.")
def ethanol_prices(c):
    d = molecules.lewis(c, ETHANOL, bond=1.35)
    m, total = d.mol, 0.0
    middle = np.mean(d.at, axis=0)
    for b in m.bonds:
        kind = "".join(sorted(m.atoms[b.a].symbol + m.atoms[b.b].symbol))
        total += PRICE[kind]
        p, q = d.at[b.a], d.at[b.b]
        u = (q - p) / np.hypot(*(q - p))
        n = np.array([-u[1], u[0]])
        n = n if n @ ((p + q) / 2 - middle) > 0 else -n
        c.label((p + q) / 2, f"{PRICE[kind]}", pos=float(np.degrees(np.arctan2(n[1], n[0]))), gap=3, size="footnotesize",
                color="accent" if kind != "CH" else "muted")
    assert round(total, 1) == 3200.7 and len(m.bonds) == 8
