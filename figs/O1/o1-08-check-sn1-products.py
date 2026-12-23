"""O1, Chapter 8, fig:sub-check-products. One bromide with a hand and three possible products, for the check questions."""

import numpy as np
from _o1_08 import page, way, words

from chb.figlib import FULL, figure, molecules

ROW = (("start", "3-bromo-3-methylhexane-s"), ("A", "3-methylhexan-3-ol-r"), ("B", "3-methylhexan-3-ol-s"), ("C", "3-methylhexan-2-ol"))


@figure("o1-08-check-sn1-products", size=(FULL, 1.35), kind="structure",
        alt="A bromide with one hand: a chain of six carbon atoms with bromine and a methyl group at the third one. Then three alcohols. A has OH in the place of bromine, with "
            "the other hand; B has it with the same hand; C has OH at the second carbon atom of the chain, and only a methyl group and hydrogen at the third one.")
def check_products(c):
    page(c, FULL, 1.35)
    for x, (letter, name) in zip((1.5, 5.6, 8.75, 11.95), ROW, strict=True):
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.array(mol.xy)
        middle = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=np.array([x, 2.0]) + molecules.BOND * (xy[0] - middle))
        words(c, x, 0.35, letter, "mutedtext" if letter == "start" else "accent")
    way(c, 3.2, 2.0, 0.75)
