"""F4, Chapter 5, fig:ske-nitrogen. Nitrogen in four molecules: its bonds, its lone pairs and its charge."""

from _f4_skel import COUNT, centred, page, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
FOUR = (("trimethylamine", molecules.structure("structures/trimethylamine.yaml"), 2),
        ("acetamide", molecules.structure("structures/acetamide.yaml"), 3),
        ("pyridine", molecules.structure("structures/pyridine.yaml"), 4),
        ("ammonium ion", molecules.structure("structures/ammonium.yaml"), 1))


def account(mol, n):
    """Bonds with the hydrogens, lone pairs and charge of atom n, and a test: 5 electrons, less those that it keeps."""
    i = n - 1
    assert mol.atoms[i].symbol == "N"
    b = sum(x.order for x in mol.bonds if i in (x.a, x.b)) + mol.atoms[i].h
    pairs, q = mol._free(i) // 2, mol.atoms[i].charge
    assert 5 - 2 * pairs - b == q and 2 * pairs + 2 * b == 8
    return b, pairs, q


@figure("f4-05-nitrogen-four-faces", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Four molecules with their lone pairs. Trimethylamine: three lines at N, one pair. Acetamide: NH2 with one line and one pair. "
            "Pyridine: N in a ring with a double and a single line, one pair. The ammonium ion: four hydrogens, no pair, a plus. The first "
            "three have 3 bonds, 1 pair and no charge. The last has 4 bonds, no pair and the charge plus one.")
def nitrogen_four_faces(c):
    page(c, FULL, 2.15)
    for k, (name, mol, n) in enumerate(FOUR):
        x = 1.75 + 3.32 * k
        b, pairs, q = account(mol, n)
        if k == 3:
            centred(c, (x, 3.85), lambda cc, at, mol=mol: molecules.lewis(cc, mol, at))
        else:
            skeleton(c, mol, (x, 3.85), pairs=(n,))
        c.text((x, 2.0), r"\strut " + name)
        c.text((x, 1.35), rf"\strut {b} bonds", color=COUNT)
        c.text((x, 0.85), r"\strut " + ("1 pair" if pairs == 1 else "no pair"), color=COUNT)
        c.text((x, 0.35), r"\strut " + ("no charge" if q == 0 else "charge +1"), color=COUNT)
