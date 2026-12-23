"""O1, Chapter 3, fig:whe-colouring-maps. The twelve molecules of the colouring page as charge maps, with the charges of data/O1/charges-o1."""

from _o1_03 import molecules, page, words
from _o1_charge import chargemap, charges, places, strip

from chb.figlib import FULL, figure

H = 3.6
TWELVE = [("ethanol", "ethanol", molecules.structure("structures/ethanol.yaml"), 0, 0),
          ("dimethyl ether", "dimethyl-ether", molecules.structure("structures/dimethyl-ether.yaml"), 0, 0),
          ("propan-2-one", "acetone", molecules.structure("structures/acetone.yaml"), 0, 0),
          ("ethanoic acid", "acetic-acid", molecules.structure("structures/acetic-acid.yaml"), 0, 0),
          ("methylamine", "methylamine", molecules.structure("structures/methylamine.yaml"), 0, 0),
          ("bromomethane", "bromomethane", molecules.structure("structures/bromomethane.yaml"), 0, 0),
          ("propene", "propene", molecules.structure("structures/propene.yaml"), 0, 0),
          ("ethyne", "ethyne", molecules.structure("structures/ethyne.yaml"), 0, 0),
          ("phenol", "phenol", molecules.structure("structures/phenol.yaml"), 0, 0),
          ("oxirane", "oxirane", molecules.structure("structures/oxirane.yaml"), 0, 90),
          ("trichloroethanoic acid", "trichloroethanoic-acid", molecules.structure("structures/trichloroethanoic-acid.yaml"), 0, 0),
          ("4-bromobutan-1-ol", "4-bromobutan-1-ol", molecules.structure("structures/4-bromobutan-1-ol.yaml"), 0, 0)]


@figure("o1-03-colouring-maps", size=(FULL, H), kind="structure", alt="Twelve charge maps")
def maps(c):
    page(c, FULL, H)
    for k, (name, key, mol, turn, tilt) in enumerate(TWELVE):
        x, y = 1.6 + 3.3 * (k % 4), 7.95 - 2.85 * (k // 4)
        chargemap(c, mol, charges(key), at=(x, y), turn=turn, tilt=tilt, scale=0.36, xyz=places(key))
        words(c, x, y - 1.32, f"{k + 1}  {name}", "mutedtext", size="footnotesize")
    strip(c, 4.6, 0.12, 4.0)
