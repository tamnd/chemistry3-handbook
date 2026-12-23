"""O1, Chapter 8, fig:sub-problem-six. Six starts with their partners, for a problem."""

import numpy as np
from _o1_08 import IN, page, way, words

from chb.figlib import FULL, figure, molecules

SIX = (("A", "1-bromobutane", r"$\mathrm{I^-}$"), ("B", "2-bromobutane-s", r"$\mathrm{CN^-}$"), ("C", "2-iodooctane-r", r"$\mathrm{OH^-}$"),
       ("D", "1-bromo-4-methylcyclohexane-cis", r"$\mathrm{CH_3S^-}$"), ("E", "3-bromo-3-methylhexane-s", "in water"), ("F", "bromomethane", r"$\mathrm{NH_3}$"))


@figure("o1-08-problem-six-exchanges", size=(FULL, 2.5), kind="structure",
        alt="Six bromides or iodides, each with the arrow of a reaction and a partner. A: 1-bromobutane and iodide. B: 2-bromobutane with one hand and cyanide. C: 2-iodooctane with one hand and "
            "hydroxide. D: a ring of six with bromine and a methyl group at opposite corners, both on the same side, and the ion CH3S minus. E: 3-bromo-3-methylhexane with one hand, in water. "
            "F: CH3Br and ammonia.")
def six(c):
    page(c, FULL, 2.5)
    for k, (letter, name, partner) in enumerate(SIX):
        x, y = (1.6, 5.7, 10.2)[k % 3], (4.6, 1.4)[k // 3]
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.array(mol.xy)
        middle, wide = (xy.min(axis=0) + xy.max(axis=0)) / 2, np.ptp(xy[:, 0])
        b = 0.55
        molecules.skeletal(c, mol, at=np.array([x, y]) + b * (xy[0] - middle), bond=b)
        words(c, (0.2, 4.3, 8.0)[k % 3], y + 1.2, letter, "accent", "right")
        end = x + b * wide / 2 + 0.35
        way(c, end, y, 0.9)
        words(c, end + 0.42, y + 0.32, partner, IN)
