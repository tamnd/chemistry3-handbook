"""O1, Chapter 3, fig:whe-colouring-maps. The eight molecules of the colouring page as charge maps, with the charges of data/O1/charges-o1."""

from _o1_03 import molecules, page, words
from _o1_charge import chargemap, charges, places, strip

from chb.figlib import FULL, figure

H = 2.7
EIGHT = [("ethanol", "ethanol", molecules.structure("structures/ethanol.yaml"), 0, 0),
         ("dimethyl ether", "dimethyl-ether", molecules.structure("structures/dimethyl-ether.yaml"), 0, 0),
         ("propan-2-one", "acetone", molecules.structure("structures/acetone.yaml"), 0, 0),
         ("ethanoic acid", "acetic-acid", molecules.structure("structures/acetic-acid.yaml"), 0, 0),
         ("methylamine", "methylamine", molecules.structure("structures/methylamine.yaml"), 0, 0),
         ("bromomethane", "bromomethane", molecules.structure("structures/bromomethane.yaml"), 0, 0),
         ("propene", "propene", molecules.structure("structures/propene.yaml"), 0, 0),
         ("oxirane", "oxirane", molecules.structure("structures/oxirane.yaml"), 0, 90)]


@figure("o1-03-colouring-maps", size=(FULL, H), kind="structure",
        alt="Eight charge maps with the numbers of the colouring page. Ethanol: red at oxygen, blue at the hydrogen on oxygen. Dimethyl ether: red at oxygen, pale "
            "blue at both ends. Propan-2-one: strong red at oxygen. Ethanoic acid: red at the oxygen of the double bond, blue at the hydrogen on oxygen. "
            "Methylamine: strong red at nitrogen, pale blue hydrogens. Bromomethane: a wide pale red at bromine, blue at the other end. Propene: a pale red "
            "field at the double bond. Oxirane: red at oxygen, pale blue at the two carbon atoms.")
def maps(c):
    page(c, FULL, H)
    for k, (name, key, mol, turn, tilt) in enumerate(EIGHT):
        x, y = 1.6 + 3.3 * (k % 4), 5.65 - 2.75 * (k // 4)
        chargemap(c, mol, charges(key), at=(x, y), turn=turn, tilt=tilt, scale=0.36, xyz=places(key))
        words(c, x, y - 1.36, f"{k + 1}  {name}", "mutedtext", size="footnotesize")
    strip(c, 4.6, 0.2, 4.0)
