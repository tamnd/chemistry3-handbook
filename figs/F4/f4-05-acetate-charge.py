"""F4, Chapter 5, fig:ske-acetate. Acetic acid and the acetate ion: one hydrogen less, and one minus."""

from _f4_skel import COUNT, MARK, page, skeleton

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"
ACID = molecules.structure("structures/ethanoic-acid.yaml")
ION = molecules.structure("structures/ethanoate.yaml")
assert (ACID.counts["H"], ACID.charge, ION.counts["H"], ION.charge) == (4, 0, 3, -1)


@figure("f4-05-acetate-charge", size=(WIDE, 1.55), aspect="auto", kind="structure",
        alt="On the left the skeleton of acetic acid with O and OH, C2H4O2. An arrow with the words H plus goes. On the right the acetate "
            "ion with O and an O with a minus, C2H3O2 with one minus.")
def acetate_charge(c):
    page(c, WIDE, 1.55)
    skeleton(c, ACID, (2.2, 2.6))
    skeleton(c, ION, (8.6, 2.6))
    c.arrow((4.5, 2.45), (6.3, 2.45), color=MARK, width=1.4)
    c.label((5.4, 2.85), r"-\,\mathrm{H^+}", pos="center", color=MARK)
    c.text((2.2, 1.0), r"\strut acetic acid")
    c.text((8.6, 1.0), r"\strut acetate ion")
    c.label((2.2, 0.45), r"\mathrm{C_2H_4O_2}", pos="center", color=COUNT)
    c.label((8.6, 0.45), r"\mathrm{C_2H_3O_2^{\,-}}", pos="center", color=COUNT)
