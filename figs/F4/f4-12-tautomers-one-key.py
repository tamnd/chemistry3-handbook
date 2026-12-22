"""F4, Chapter 12, fig:smi-tautomers. A hydrogen on oxygen or on nitrogen: two drawings, two SMILES, one InChI."""

from _f4_12 import MARK, molecules, mono, numbered, page, skeleton, tint

from chb.figlib import FULL, figure

TWO = ((molecules.structure("structures/2-hydroxypyridine.yaml"), "2-hydroxypyridine"), (molecules.structure("structures/2-pyridone.yaml"), "2-pyridone"))
INCHI = "InChI=1S/C5H5NO/c7-5-3-1-2-4-6-5/h1-4H,(H,6,7)"


@figure("f4-12-tautomers-one-key", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Left 2-hydroxypyridine, a ring of five carbons and a nitrogen with an OH group beside the nitrogen. Right 2-pyridone, the same ring with a double bond to "
            "oxygen and a hydrogen on the nitrogen. Arrows go both ways between them. Under each its own SMILES, and under both one InChI.")
def tautomers(c):
    page(c, FULL, 1.95)
    for x, (mol, name) in zip((3.4, 10.05), TWO, strict=True):
        numbered(INCHI, mol)
        skeleton(c, mol, (x, 3.7), 0.75)
        c.text((x, 2.25), rf"\strut {name}", color="mutedtext")
        c.text((x, 1.75), mono(mol.smiles), size="small")
        c.arrow((x, 1.45), (x + (6.73 - x) * 0.22, 0.98), color="muted", width=1.0)
    c.arrow((5.75, 3.8), (7.7, 3.8), color=MARK, width=1.3)
    c.arrow((7.7, 3.5), (5.75, 3.5), color=MARK, width=1.3)
    c.rounded_rect(1.9, 0.2, 11.56, 0.85, 0.08, fill=tint(MARK, 0.88), color=MARK, width=1.0)
    c.text((6.73, 0.525), mono(INCHI), size="small")
