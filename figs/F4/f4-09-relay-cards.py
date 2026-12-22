"""F4, Chapter 9, fig:grp-relay-cards. Twenty cards for the relay of names."""

import numpy as np
from _f4_groups import MARK, page, skeleton

from chb.figlib import FULL, figure, molecules

CARDS = (
    molecules.structure("structures/propan-2-ol.yaml"),
    molecules.structure("structures/butan-2-one.yaml"),
    molecules.structure("structures/butanal.yaml"),
    molecules.structure("structures/butanoic-acid.yaml"),
    molecules.structure("structures/ethyl-acetate.yaml"),
    molecules.structure("structures/butan-1-amine.yaml"),
    molecules.structure("structures/2-methylpropanamide.yaml"),
    molecules.structure("structures/3-methylbutan-1-ol.yaml"),
    molecules.structure("structures/lactic-acid.yaml"),
    molecules.structure("structures/glycine.yaml"),
    molecules.structure("structures/3-hydroxybutan-2-one.yaml"),
    molecules.structure("structures/butane-2-3-dione.yaml"),
    molecules.structure("structures/2-aminoethan-1-ol.yaml"),
    molecules.structure("structures/4-oxopentanoic-acid.yaml"),
    molecules.structure("structures/ethanedioic-acid.yaml"),
    molecules.structure("structures/4-hydroxypent-2-enoic-acid.yaml"),
    molecules.structure("structures/5-chlorohex-3-en-2-ol.yaml"),
    molecules.structure("structures/citric-acid.yaml"),
    molecules.structure("structures/paracetamol.yaml"),
    molecules.structure("structures/aspirin.yaml"),
)


@figure("f4-09-relay-cards", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Twenty cards in four rows of five, each with a number and a skeleton. 1 to 8 have one group: an OH, a C=O in a "
            "chain, a CHO, an acid, an ester, an NH2, an amide and an OH on a branched chain. 9 to 15 have two or more groups "
            "on a short chain. 16 is an acid with a double line and an OH, 17 a chain with Cl, a double line and an OH, 18 "
            "has three acids and an OH, 19 is a ring with OH and an amide, 20 is a ring with an acid and an ester.")
def relay_cards(c):
    page(c, FULL, 3.6)
    for k, mol in enumerate(CARDS):
        last = k // 5 == 3                          # the last row is higher, and the card of citric acid is wider
        w, h = (3.35 if k == 17 else 2.35) if last else 2.55, 2.6 if last else 2.0
        x, y = 0.05 + (k % 5) * ((2.5 if last else 2.7)) + (1.0 if k > 17 else 0), 0.05 if last else 7.1 - (k // 5) * 2.14
        c.rounded_rect(x, y, x + w, y + h, 0.12, color="muted", width=0.8)
        c.text((x + 0.3, y + h - 0.28), rf"\strut \textbf{{{k + 1}}}", color=MARK, size="footnotesize")
        wide, high = np.ptp(np.array(mol.xy), axis=0)
        skeleton(c, mol, (x + w / 2 + (0.2 if k == 17 else 0), y + h / 2 - 0.12), min(0.5 if last else 0.6, (2.2 if k == 17 else 1.6) / max(wide, 0.1), (2.0 if last else 1.15) / max(high, 0.1)))
