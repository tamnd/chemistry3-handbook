"""O1, Chapter 3, fig:whe-problem-medicine. 2-Hydroxybenzoic acid with letters at three hydrogen atoms."""

from _o1_03 import hydrogens, molecules, page, put, tag

from chb.figlib import figure

W, H = 3.1, 1.75
MOL = molecules.structure("structures/salicylic-acid.yaml")
LETTER = {3: "a", 10: "b", 6: "c"}
assert MOL.atoms[2].h == 1 and MOL.atoms[9].h == 1 and MOL.neighbours(3) == [2]


@figure("o1-03-problem-medicine-acid", size=(W, H), kind="structure",
        alt="The structure of 2-hydroxybenzoic acid: a benzene ring with a group COOH and beside it a group O-H. The hydrogen of COOH has the letter a, the "
            "hydrogen of the group O-H the letter b, and one hydrogen of the ring the letter c.")
def medicine(c):
    page(c, W, H)
    d = put(c, lambda cc, p: molecules.skeletal(cc, MOL, p, bond=0.82, h=(3, 10, 6)), 1.4, 2.2)
    for atom, h in hydrogens(MOL, (3, 10, 6)):
        tag(c, d, h, LETTER[atom])
