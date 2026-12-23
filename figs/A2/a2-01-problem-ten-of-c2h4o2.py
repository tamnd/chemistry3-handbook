"""A2, Chapter 1, fig:clu-ten. The ten molecules with the formula C2H4O2 in a mixed order, each with a letter, for exr:clu-ten-of-two."""

from _a2_01 import draw
from _a2 import page
from _a2_evidence import card

from chb.figlib import FULL, figure, molecules

H = 2.0
TEN = ("ethenyl-hydroperoxide", "ethanoic-acid", "1-3-dioxetane", "1e-ethene-1-2-diol", "oxiran-2-ol", "methyl-methanoate", "1-2-dioxetane", "hydroxyethanal", "ethene-1-1-diol",
       "3-methyldioxirane")
for _r in TEN:
    assert molecules.structure(f"structures/{_r}.yaml").counts == {"C": 2, "H": 4, "O": 2}


@figure("a2-01-problem-ten-of-c2h4o2", size=(FULL, H), aspect="auto", kind="structure",
        alt="Ten cards with skeletal formulas. A: C=C-O-OH. B: CH3 with C=O and OH. C: a ring of four, C and O in turn. D: HO-C=C-OH. E: a ring of three with one O and an OH. F: H-CO-O-CH3. "
            "G: a ring of four with O-O. H: HO-CH2-CHO. I: C=C with two OH on one carbon. J: a ring of three with O-O and a methyl group.")
def ten(c):
    page(c, FULL, H)
    for k, r in enumerate(TEN):
        x, y = 1.42 + 2.655 * (k % 5), 3.78 - 2.45 * (k // 5)
        card(c, x, y, 2.55, 2.3, number="ABCDEFGHIJ"[k])
        draw(c, r, x, y - 0.12, bond=0.56)
