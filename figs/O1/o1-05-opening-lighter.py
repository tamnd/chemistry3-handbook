"""O1, Chapter 5, fig:trn-opening. Butane as a liquid in a transparent lighter, and ten of its molecules at one moment."""

import numpy as np
from _o1_05 import SHARE, chain, lighter, page, words

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
H = 2.35
TEN = np.random.default_rng(7).permutation([180] * 7 + [60, 60, -60])       # the shares of Section 5.3, in ten pictures
assert round(10 * SHARE[0]) == 7


@figure("o1-05-opening-lighter", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A drawing of a transparent lighter, two thirds full of a clear liquid. An arrow leads to ten small pictures of butane "
            "molecules, each a chain of four carbon atoms with its hydrogens, turned in space in ten ways. Some chains are "
            "stretched and some are bent.")
def opening(c):
    page(c, FULL, H)
    lighter(c, 0.75, 0.45, level=0.72)
    c.circle((2.1, 1.3), 0.12, color="accent", width=1.1)
    c.path([(2.22, 1.36), (3.55, 2.75)], color="accent", width=1.1, arrow="->")
    mol = molecules.structure("structures/butane.yaml")
    rng = np.random.default_rng(12)
    for k, turn in enumerate(TEN):
        x, y = 4.75 + 1.95 * (k % 5), 4.3 - 2.25 * (k // 5)
        xyz = chain([float(turn)])
        xyz = xyz - xyz[:4].mean(0)
        c.rounded_rect(x - 0.92, y - 1.0, x + 0.92, y + 1.0, 0.12, color="muted", width=0.6)
        models.molecule(c, mol, float(rng.uniform(-32, 32)), float(rng.uniform(-28, 28)), 0.34, (x, y), xyz=xyz)
    words(c, 8.65, 0.45, "ten molecules, photographed at one moment")
