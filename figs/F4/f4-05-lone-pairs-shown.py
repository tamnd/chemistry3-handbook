"""F4, Chapter 5, fig:ske-pairs. Paracetamol without and with its lone pairs."""

from _f4_skel import page, skeleton

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"
MOL = molecules.structure("structures/paracetamol.yaml")
assert MOL.formula == "C8H9NO2" and [MOL._free(i) for i, a in enumerate(MOL.atoms) if a.symbol != "C"] == [4, 2, 4]


@figure("f4-05-lone-pairs-shown", size=(WIDE, 1.6), aspect="auto", kind="structure",
        alt="The skeleton of paracetamol two times. On the left with no electrons. On the right with two dots for each lone pair: one pair at "
            "the nitrogen and two at each of the two oxygens, five in all.")
def lone_pairs_shown(c):
    page(c, WIDE, 1.6)
    skeleton(c, MOL, (2.65, 2.35), bond=0.82)
    skeleton(c, MOL, (8.25, 2.35), bond=0.82, pairs="all")
    c.text((2.65, 0.4), r"\strut the usual drawing")
    c.text((8.25, 0.4), r"\strut with its five lone pairs")
