"""P1, Chapter 11, fig:sha-one-centre-at-a-time. Ethanol: three centres, each with four groups."""

import numpy as np

from chb.figlib import WIDE, domains, figure, molecules, tint

MOL = molecules.structure("structures/ethanol.yaml")


@figure("p1-11-one-centre-at-a-time", size=(WIDE, 2.0), panels=2, share=False, kind="structure",
        alt="Left the Lewis structure of ethanol with a circle round each of its two carbon atoms and round its oxygen "
            "atom, and the number 4 at each circle. Right a model of the molecule: a bent chain, with two lone pairs at the oxygen.")
def one_centre_at_a_time(a, b):
    d = molecules.lewis(a, MOL, bond=0.95)
    for i, atom in enumerate(d.mol.atoms):
        if atom.symbol == "H":
            continue
        groups = len(d.mol._near(i)) + len(d.pairs.get(i, []))
        assert groups == 4
        a.circle(d.at[i], 0.3, n=48, fill=tint("accent", 0.85), color="accent", width=0.8, layer=0)
        a.text(np.asarray(d.at[i]) + {0: (-0.1, -0.5), 1: (0, -0.52), 2: (0, 0.52)}[i], "4", color="accent")
    a.caption = "count at one atom, then at the next"
    domains.molecule(b, MOL, turn=20, tilt=12, scale=0.85)
    b.caption = "the whole is not flat"
