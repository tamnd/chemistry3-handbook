"""F4, Chapter 5, fig:ske-costs-two. Hexane, hex-1-ene and cyclohexane: a ring or a double line costs two hydrogens."""

from _f4_skel import COUNT, MARK, MINUS, page, skeleton

from chb.figlib import FULL, figure, molecules

THREE = (("hexane", molecules.structure("structures/hexane.yaml"), 1.0, "no ring, no double line"),
         ("hex-1-ene", molecules.structure("structures/hex-1-ene.yaml"), 1.0, "one double line"),
         ("cyclohexane", molecules.structure("structures/cyclohexane.yaml"), 1.0, "one ring"))
assert [m.formula for _, m, *_ in THREE] == ["C6H14", "C6H12", "C6H12"]


@figure("f4-05-ring-costs-two", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Three skeletons with six carbons. Hexane is a zigzag, C6H14. Hex-1-ene has a double line at one end, C6H12. Cyclohexane is a "
            "ring of six, C6H12. An arrow from hexane to each of the others has the words minus two H.")
def ring_costs_two(c):
    page(c, FULL, 1.9)
    for x, (name, mol, _, words) in zip((2.2, 7.2, 11.6), THREE, strict=True):
        skeleton(c, mol, (x, 3.45), bond=0.8)
        c.text((x, 1.75), r"\strut " + name)
        c.label((x, 1.15), rf"\mathrm{{C_6H_{{{mol.counts['H']}}}}}", pos="center", color=COUNT)
        c.text((x, 0.45), r"\strut " + words, color=MARK)
    for a, b in ((4.35, 5.05), (9.35, 10.05)):
        if a < 9:
            c.arrow((a - 0.15, 2.0), (b + 0.35, 2.0), color=MINUS, width=1.3)
            c.label(((a + b) / 2 + 0.1, 2.4), r"-2\,\mathrm{H}", pos="center", color=MINUS)
        else:
            c.text(((a + b) / 2 - 0.1, 3.45), r"\strut or")
