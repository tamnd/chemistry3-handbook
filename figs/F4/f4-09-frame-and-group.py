"""F4, Chapter 9, fig:grp-frame. The same chain of four carbons with six different groups."""

from _f4_groups import bent, ending, has, marked, page

from chb.figlib import FULL, figure, molecules

SIX = ((has(molecules.structure("structures/butan-1-ol.yaml"), "alcohol"), "ol", "alcohol"),
       (has(molecules.structure("structures/butanal.yaml"), "aldehyde"), "al", "aldehyde"),
       (has(molecules.structure("structures/butanoic-acid.yaml"), "acid"), "oic acid", "acid"),
       (has(molecules.structure("structures/butan-1-amine.yaml"), "amine"), "amine", "amine"),
       (has(molecules.structure("structures/butanamide.yaml"), "amide"), "amide", "amide"),
       (has(molecules.structure("structures/butanenitrile.yaml"), "nitrile"), "nitrile", "nitrile"))


@figure("f4-09-frame-and-group", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Six skeletons with the same chain of four carbons. The group at the right end differs and has a coloured band: butan-1-ol, "
            "butanal and butanoic acid in the first row, butan-1-amine, butanamide and butanenitrile in the second row.")
def frame_and_group(c):
    page(c, FULL, 2.55)
    for k, (mol, tail, kind) in enumerate(SIX):
        x, y = 2.35 + 4.4 * (k % 3), 5.35 - 3.1 * (k // 3)
        n = len(mol.atoms)
        # butanenitrile has the last carbon in the group, on a straight line with N
        angles = (30, -30, 30, 30) if kind == "nitrile" else (30, -30, 30, -30) if n == 5 else (30, -30, 30, 90, -30)
        assert mol.smiles.startswith("CCC") and [a.symbol for a in mol.atoms[:4]] == ["C"] * 4
        marked(c, bent(mol, *angles), (x, y), bond=0.8, r=0.23)
        ending(c, (x, y - 1.35), mol.name, tail, kind)
