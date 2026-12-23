"""O1, Chapter 3, fig:whe-colouring-page. Eight structures without lone pairs, for the lab with two pencils."""

from _o1_03 import molecules, page, words

from chb.figlib import FULL, figure

H = 2.3
EIGHT = [("ethanol", molecules.structure("structures/ethanol.yaml"), (3,)), ("dimethyl ether", molecules.structure("structures/dimethyl-ether.yaml"), ()),
         ("propan-2-one", molecules.structure("structures/acetone.yaml"), ()), ("ethanoic acid", molecules.structure("structures/acetic-acid.yaml"), (4,)),
         ("methylamine", molecules.structure("structures/methylamine.yaml"), (2,)), ("bromomethane", molecules.structure("structures/bromomethane.yaml"), (1,)),
         ("propene", molecules.structure("structures/propene.yaml"), ()), ("oxirane", molecules.structure("structures/oxirane.yaml"), (1, 2))]


def draw(c, mol, apart, x, y):
    """The structure with its middle at (x, y)."""
    full = mol.with_hydrogens(apart)
    trial = molecules.skeletal(c.__class__(), full, (0, 0), 0.8, letters="all")
    a, b, e, f = trial.box
    return molecules.skeletal(c, full, (x - (a + e) / 2, y - (b + f) / 2), 0.8, letters="all")


@figure("o1-03-colouring-page", size=(FULL, H), kind="structure",
        alt="Eight structures in two rows, with numbers and names and without lone pairs: 1 ethanol, 2 dimethyl ether, 3 propan-2-one, 4 ethanoic acid, "
            "5 methylamine, 6 bromomethane, 7 propene, 8 oxirane.")
def colouring(c):
    page(c, FULL, H)
    for k, (name, mol, apart) in enumerate(EIGHT):
        x, y = 1.55 + 3.3 * (k % 4), 4.85 - 2.95 * (k // 4)
        draw(c, mol, apart, x, y)
        words(c, x, y - (1.1 if k < 4 else 1.4), f"{k + 1}  {name}", "mutedtext", size="footnotesize")
