"""F4, Chapter 9, fig:grp-twenty. Twenty substances of the kitchen with their old names."""

import numpy as np
from _f4_groups import KINDS, ORDER, glow, groups, page, skeleton
from _f4_tags import STRUT

from chb.figlib import FULL, figure, molecules

WALL = (
    (molecules.structure("structures/acetic-acid.yaml"), "acetic acid"),
    (molecules.structure("structures/butanoic-acid.yaml"), "butyric acid"),
    (molecules.structure("structures/lactic-acid.yaml"), "lactic acid"),
    (molecules.structure("structures/malic-acid.yaml"), "malic acid"),
    (molecules.structure("structures/citric-acid.yaml"), "citric acid"),
    (molecules.structure("structures/ethanedioic-acid.yaml"), "oxalic acid"),
    (molecules.structure("structures/sorbic-acid.yaml"), "sorbic acid"),
    (molecules.structure("structures/benzoic-acid.yaml"), "benzoic acid"),
    (molecules.structure("structures/stearic-acid.yaml"), "stearic acid"),
    (molecules.structure("structures/glycine.yaml"), "glycine"),
    (molecules.structure("structures/ethyl-acetate.yaml"), "ethyl acetate"),
    (molecules.structure("structures/3-methylbutyl-ethanoate.yaml"), "isoamyl acetate"),
    (molecules.structure("structures/ethyl-butanoate.yaml"), "ethyl butyrate"),
    (molecules.structure("structures/methyl-salicylate.yaml"), "methyl salicylate"),
    (molecules.structure("structures/vanillin.yaml"), "vanillin"),
    (molecules.structure("structures/cinnamaldehyde.yaml"), "cinnamaldehyde"),
    (molecules.structure("structures/butane-2-3-dione.yaml"), "diacetyl"),
    (molecules.structure("structures/3-hydroxybutan-2-one.yaml"), "acetoin"),
    (molecules.structure("structures/glycerol.yaml"), "glycerol"),
    (molecules.structure("structures/menthol.yaml"), "menthol"),
)
SECOND = (1.1, 3.05, 5.05, 8.5, 12.35)              # stearic acid needs a wide place


@figure("f4-09-kitchen-table-of-names", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Twenty skeletons in four rows of five, each with its old name: acetic, butyric, lactic, malic and citric acid; "
            "oxalic, sorbic, benzoic and stearic acid and glycine; ethyl acetate, isoamyl acetate, ethyl butyrate, methyl "
            "salicylate and vanillin; cinnamaldehyde, diacetyl, acetoin, glycerol and menthol. The group that makes the "
            "ending of the systematic name has a band in its colour.")
def kitchen_table_of_names(c):
    page(c, FULL, 3.6)
    for k, (mol, name) in enumerate(WALL):
        x, y = (SECOND[k - 5] if k // 5 == 1 else 1.42 + 2.64 * (k % 5)), 8.1 - 2.27 * (k // 5)
        xy = np.array(mol.xy)
        wide, high = np.ptp(xy, axis=0)
        bond = min(0.55, (4.7 if len(xy) > 15 else 2.1) / max(wide, 0.1), 1.25 / max(high, 0.1), 0.42 if name == "glycine" else 1)
        if name == "citric acid":                       # wider, so that the OH stays free of the acid at its right
            y, bond = y + 0.13, 0.42
        d = skeleton(c, mol, (x, y), bond)
        found = groups(mol)
        winner = min((kind for kind, _ in found), key=ORDER.index)
        for kind, atoms in found:
            if kind == winner:
                glow(c, d, atoms, KINDS[kind].colour, 0.26 * bond + 0.03)
        c.text((x, 7.08 - 2.27 * (k // 5)), STRUT + name, size="footnotesize", color=KINDS[winner].colour)
