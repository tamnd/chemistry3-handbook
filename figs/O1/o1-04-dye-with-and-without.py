"""O1, Chapter 4, fig:psh-dye. The dye of turmeric with its proton, and without it."""

from _o1_04 import RED, YELLOW, page, put, ring, tint, words

from chb.figlib import FULL, figure, molecules

H = 3.15


@figure("o1-04-dye-with-and-without", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two skeletal formulas of the same long molecule: a ring with OH and OCH3 at each end, and between them a chain "
            "of seven carbon atoms with double bonds, C=O and OH. The upper one is on a yellow field. In the lower one, on a "
            "red field, the oxygen atom at the left end has no hydrogen atom, three lone pairs and a minus sign.")
def dye_with_and_without(c):
    page(c, FULL, H)
    for name, y, colour, say in (("curcumin", 6.0, YELLOW, "yellow, in water or acid"), ("curcumin-minus-proton", 2.0, RED, "red, in a base")):
        mol = molecules.structure(f"structures/{name}.yaml")
        c.rounded_rect(0.2, y - 1.75, 13.25, y + 1.75, 0.12, fill=tint(colour, 0.88), color=colour, width=0.8)
        d = put(c, lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.88, pairs=(27,)), 0.75, y)
        ring(c, d.atom(27) + [-0.05, 0], 0.5, "accent", dash="dashed")
        words(c, 6.7, y - 1.4, say)
