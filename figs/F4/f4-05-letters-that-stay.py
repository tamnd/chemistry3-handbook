"""F4, Chapter 5, fig:ske-letters. Two molecules in which N, O, S and Cl keep their letters, with their hydrogens."""

from _f4_skel import page, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
CYSTEINE = molecules.structure("structures/cysteine.yaml")
DICLOFENAC = molecules.structure("structures/diclofenac.yaml")
assert CYSTEINE.formula == "C3H7NO2S" and DICLOFENAC.formula == "C14H11Cl2NO2"


@figure("f4-05-letters-that-stay", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two skeletons. Cysteine has a short chain with the letters HS, NH2, O and OH. Diclofenac has two rings joined by NH, two "
            "letters Cl on one ring, and an O and an OH at a short chain on the other ring.")
def letters_that_stay(c):
    page(c, FULL, 2.4)
    for x, mol, name, tex in ((3.3, CYSTEINE, "cysteine", r"\mathrm{C_3H_7NO_2S}"),
                              (9.7, DICLOFENAC, "diclofenac", r"\mathrm{C_{14}H_{11}Cl_2NO_2}")):
        skeleton(c, mol, (x, 3.75), bond=0.95)
        c.text((x, 0.95), r"\strut " + name)
        c.label((x, 0.45), tex, pos="center", color="mutedtext")
