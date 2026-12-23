"""O1, Chapter 3, fig:whe-eight. Charge maps of eight small molecules in one scale of colours, with the charges of data/O1/charges-o1."""

from _o1_03 import molecules, page, words
from _o1_charge import chargemap, charges, places, strip

from chb.figlib import FULL, figure

H = 3.6
EIGHT = [("methane", "methane", molecules.structure("structures/methane.yaml"), 20, 20, ()),
         ("ethene, from above", "ethene", molecules.structure("structures/ethene.yaml"), 0, 90, ()),
         ("propan-2-one", "acetone", molecules.structure("structures/acetone.yaml"), 0, 0, ((4, "-"),)),
         ("chloromethane", "chloromethane", molecules.structure("structures/chloromethane.yaml"), 90, 0, ((2, "-"), (1, "+"))),
         ("water", "water", molecules.structure("structures/water.yaml"), 0, 0, ((1, "-"), (2, "+"), (3, "+"))),
         ("methanol", "methanol", molecules.structure("structures/methanol.yaml"), 90, 0, ((2, "-"), (6, "+"))),
         ("ammonia", "ammonia", molecules.structure("structures/ammonia.yaml"), 0, 20, ((1, "-"),)),
         ("ethyne", "ethyne", molecules.structure("structures/ethyne.yaml"), 0, 0, ((3, "+"), (4, "+")))]


@figure("o1-03-eight-molecules-one-scale", size=(FULL, H), kind="structure",
        alt="Charge maps of eight molecules. Methane is white everywhere. Ethene from above is white with a pale red field between the two carbon atoms and pale blue "
            "corners. Propan-2-one is red at its oxygen atom and pale blue below. Chloromethane is pale red round chlorine and pale blue at the carbon end. Water, "
            "methanol and ammonia are red on the side of oxygen or nitrogen and blue at the hydrogens of these atoms. Ethyne has a pale red belt in its middle and "
            "blue ends.")
def eight(c):
    page(c, FULL, H)
    for k, (name, key, mol, turn, tilt, signs) in enumerate(EIGHT):
        x, y = 1.65 + 3.3 * (k % 4), 7.3 - 3.75 * (k // 4)
        chargemap(c, mol, charges(key), at=(x, y), turn=turn, tilt=tilt, scale=0.46, xyz=places(key), signs=signs)
        words(c, x, y - 1.72, name, "mutedtext")
    strip(c, 4.6, 0.3, 4.0)
