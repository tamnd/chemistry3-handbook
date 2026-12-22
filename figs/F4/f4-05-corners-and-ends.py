"""F4, Chapter 5, fig:ske-corners-ends. Where the carbons are in four skeletons."""

from _f4_skel import COUNT, MARK, dots, page, skeleton

from chb.figlib import FULL, figure, molecules

FOUR = (("ethane", molecules.structure("structures/ethane.yaml"), 1.35), ("propane", molecules.structure("structures/propane.yaml"), 4.35),
        ("2-methylbutane", molecules.structure("structures/2-methylbutane.yaml"), 7.75), ("hexane", molecules.structure("structures/hexane.yaml"), 11.4))


@figure("f4-05-corners-and-ends", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Four skeletons above, and below the same four with a dot on each carbon. Ethane is one line with two ends: 2 carbons. "
            "Propane has two ends and one corner: 3 carbons. 2-Methylbutane has three ends and two corners: 5 carbons. Hexane has "
            "two ends and four corners: 6 carbons.")
def corners_and_ends(c):
    page(c, FULL, 1.85)
    for name, mol, x in FOUR:
        near = [len(mol._near(i)) for i in range(len(mol.atoms))]
        ends, corners = near.count(1), len(near) - near.count(1)
        skeleton(c, mol, (x, 3.9))
        d = skeleton(c, mol, (x, 2.2))
        dots(c, d, range(1, len(near) + 1), {i + 1: COUNT if n == 1 else MARK for i, n in enumerate(near)})
        c.text((x, 1.15), r"\strut " + name)
        word = "corner" if corners == 1 else "corners"
        c.text((x, 0.7), rf"\strut {ends} ends" + (f" + {corners} {word}" if corners else ""), color="mutedtext")
        c.text((x, 0.25), rf"\strut {ends + corners} carbons", color=MARK)
