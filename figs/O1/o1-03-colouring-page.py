"""O1, Chapter 3, fig:whe-colouring-page. Twelve structures without lone pairs, for the lab with two pencils."""

from _o1_03 import molecules, page, words

from chb.figlib import FULL, figure

H = 3.6
SMALL, LINE = 0.88, 0.76
TWELVE = [("ethanol", molecules.structure("structures/ethanol.yaml"), (3,)), ("dimethyl ether", molecules.structure("structures/dimethyl-ether.yaml"), ()),
          ("propan-2-one", molecules.structure("structures/acetone.yaml"), ()), ("ethanoic acid", molecules.structure("structures/acetic-acid.yaml"), (4,)),
          ("methylamine", molecules.structure("structures/methylamine.yaml"), (2,)), ("bromomethane", molecules.structure("structures/bromomethane.yaml"), (1,)),
          ("propene", molecules.structure("structures/propene.yaml"), ()), ("ethyne", molecules.structure("structures/ethyne.yaml"), (1, 2)),
          ("phenol", molecules.structure("structures/phenol.yaml"), None), ("oxirane", molecules.structure("structures/oxirane.yaml"), (1, 2)),
          ("trichloroethanoic acid", molecules.structure("structures/trichloroethanoic-acid.yaml"), (7,)),
          ("4-bromobutan-1-ol", molecules.structure("structures/4-bromobutan-1-ol.yaml"), None)]


def draw(c, name, mol, apart, x, y):
    """The structure with its middle at (x, y). apart None: a skeletal formula, with the hydrogen of O-H."""
    if apart is None:
        full, bond, letters = mol.with_hydrogens((1,)), LINE if name == "phenol" else 0.68, ()
    else:
        full, bond, letters = mol.with_hydrogens(apart), 0.8 if name.startswith("tri") else SMALL, "all"
        if name == "ethyne":
            full.xy = [(0, 0), (1, 0), (-1, 0), (2, 0)]
    trial = molecules.skeletal(c.__class__(), full, (0, 0), bond, letters=letters)
    a, b, e, f = trial.box
    return molecules.skeletal(c, full, (x - (a + e) / 2, y - (b + f) / 2), bond, letters=letters)


@figure("o1-03-colouring-page", size=(FULL, H), kind="structure",
        alt="Twelve structures in three rows, with numbers and names and without lone pairs: 1 ethanol, 2 dimethyl ether, 3 propan-2-one, 4 ethanoic acid, "
            "5 methylamine, 6 bromomethane, 7 propene, 8 ethyne, 9 phenol, 10 oxirane, 11 trichloroethanoic acid, 12 4-bromobutan-1-ol.")
def colouring(c):
    page(c, FULL, H)
    for k, (name, mol, apart) in enumerate(TWELVE):
        x, y = (1.55 + 3.3 * (k % 4), 7.85 - 2.85 * (k // 4)) if k < 8 else ((1.42, 4.0, 6.98, 10.95)[k - 8], 1.95)
        draw(c, name, mol, apart, x, y)
        words(c, x, y - (1.2 if k < 4 else 1.35 if k < 8 else 1.5), f"{k + 1}  {name}", "mutedtext", size="footnotesize")
