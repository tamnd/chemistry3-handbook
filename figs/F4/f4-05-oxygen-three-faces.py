"""F4, Chapter 5, fig:ske-oxygen. Oxygen in three places: in ethanol, in acetone and in the acetate ion."""

from _f4_skel import COUNT, page, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
THREE = (("ethanol", molecules.structure("structures/ethanol.yaml"), "2 bonds, 2 pairs", "no charge"),
         ("acetone", molecules.structure("structures/acetone.yaml"), "2 bonds, 2 pairs", "no charge"),
         ("acetate ion", molecules.structure("structures/ethanoate.yaml"), "O with a minus: 1 bond, 3 pairs", "charge −1"))


def account(mol):
    """(bonds, pairs, charge) of each oxygen."""
    out = []
    for i, a in enumerate(mol.atoms):
        if a.symbol == "O":
            b = sum(x.order for x in mol.bonds if i in (x.a, x.b)) + a.h
            assert 6 - mol._free(i) - b == a.charge and mol._free(i) + 2 * b == 8
            out.append((b, mol._free(i) // 2, a.charge))
    return out


assert [account(m) for _, m, _, _ in THREE] == [[(2, 2, 0)], [(2, 2, 0)], [(2, 2, 0), (1, 3, -1)]]


@figure("f4-05-oxygen-three-faces", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Three skeletons with the lone pairs of oxygen. Ethanol with OH: 2 bonds and 2 pairs. Acetone with a double line to O: 2 bonds "
            "and 2 pairs. The acetate ion has one O like that of acetone, and one O with a single line, 3 pairs and a minus.")
def oxygen_three_faces(c):
    page(c, FULL, 1.85)
    for x, (name, mol, words, q) in zip((2.0, 6.3, 11.0), THREE, strict=True):
        skeleton(c, mol, (x, 3.15), pairs="all")
        c.text((x, 1.5), r"\strut " + name)
        c.text((x, 0.9), r"\strut " + words, color=COUNT)
        c.text((x, 0.4), r"\strut " + q, color=COUNT)
