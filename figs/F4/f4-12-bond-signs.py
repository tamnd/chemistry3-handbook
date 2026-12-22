"""F4, Chapter 12, fig:smi-bonds. The signs of a double and a triple bond, on four small molecules."""

from _f4_12 import line, molecules, page, skeleton, text, write

from chb.figlib import FULL, figure

S = molecules.structure
FOUR = ((S("structures/ethane.yaml"), "ethane", "CC", "single: no sign"), (S("structures/ethene.yaml"), "ethene", "C=C", "double"),
        (S("structures/ethyne.yaml"), "ethyne", "C#C", "triple"), (S("structures/acetic-acid.yaml"), "acetic acid", "CC(=O)O", "double, to a side"))


@figure("f4-12-bond-signs", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four molecules with their lines. Ethane, one line between two carbons, is C C with no sign. Ethene, a double line, is C, equals, C. Ethyne, "
            "a triple line, is C, hash, C. Acetic acid, a corner with a double line to O and a single one to OH, is C, C, equals and O in brackets, O.")
def bond_signs(c):
    page(c, FULL, 1.75)
    for k, (mol, name, smi, words) in enumerate(FOUR):
        x = 1.7 + 3.35 * k
        toks = write(mol, range(1, len(mol.atoms) + 1))
        assert text(toks) == smi
        skeleton(c, mol, (x, 3.25), bond=0.95)
        line(c, x, 1.75, toks, pitch=0.3, size="large", centre=True)
        c.text((x, 1.05), rf"\strut {name}")
        c.text((x, 0.4), rf"\strut {words}", color="mutedtext")
        if k:
            c.segment((x - 1.675, 0.3), (x - 1.675, 4.2), color="light", width=0.8)
