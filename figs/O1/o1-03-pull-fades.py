"""O1, Chapter 3, fig:whe-pull. The pull of chlorine along the bonds of chloroethanoic acid, as most books tell it."""

import numpy as np
from _o1_03 import RICH, molecules, page, put, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
ACID = molecules.structure("structures/chloroethanoic-acid.yaml")
CHAIN = (2, 1, 3, 5)                    # chlorine, two carbon atoms, oxygen; the proton is the last atom


@figure("o1-03-pull-fades", size=(FULL, 2.0), kind="structure",
        alt="The Lewis structure of chloroethanoic acid. Beside the bonds stand four arrows that point to chlorine. The first, at the bond from chlorine to "
            "carbon, is thick and dark. The arrows at the next bonds are thinner and paler, and the one at the bond O-H is faint.")
def pull(c):
    page(c, FULL, 2.0)
    d = put(c, lambda cc, p: molecules.lewis(cc, ACID, p, bond=1.45), 3.3, 2.75)
    chain = [np.asarray(d.at[n - 1], float) for n in CHAIN] + [np.asarray(d.at[-1], float)]
    for k, (p, q) in enumerate(zip(chain, chain[1:], strict=False)):
        u = (p - q) / np.linalg.norm(p - q)
        n = np.array([-u[1], u[0]])
        n = n if n[1] < 0 else -n
        a, b = q + 0.32 * u + 0.3 * n, p - 0.32 * u + 0.3 * n
        c.path([a, b], color=tint(RICH, 0.27 * k), width=2.6 - 0.65 * k, arrow="->")
    words(c, chain[0][0], 0.4, "strong", "mutedtext")
    c.path([(chain[0][0] + 0.8, 0.4), (chain[-1][0] - 0.8, 0.4)], color="muted", width=0.7, arrow="->")
    words(c, chain[-1][0], 0.4, "faint", "mutedtext")
