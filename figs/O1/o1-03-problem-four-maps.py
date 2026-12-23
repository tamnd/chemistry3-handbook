"""O1, Chapter 3, fig:whe-problem-maps. Four charge maps without letters, with the charges of data/O1/charges-o1."""

from _o1_03 import molecules, page, words
from _o1_charge import chargemap, charges, places, strip

from chb.figlib import FULL, figure

H = 1.95
FOUR = [("A", "bromomethane", molecules.structure("structures/bromomethane.yaml"), 0, 0, ((2, "-"),)),
        ("B", "dimethyl-ether", molecules.structure("structures/dimethyl-ether.yaml"), 0, 0, ((2, "-"),)),
        ("C", "ethanol", molecules.structure("structures/ethanol.yaml"), 0, 0, ((3, "-"), (9, "+"))),
        ("D", "propene", molecules.structure("structures/propene.yaml"), 0, 0, ())]
assert FOUR[2][2].with_hydrogens().atoms[8].symbol == "H"


@figure("o1-03-problem-four-maps", size=(FULL, H), kind="structure",
        alt="Four charge maps without atoms. A: a large pale red round end, and a smaller pale blue end. B: a long shape with a red place in the middle of one side "
            "and pale blue ends. C: a dark red and a dark blue place side by side at one end, and white elsewhere. D: a flat shape that is nearly white, with a "
            "pale red field.")
def four(c):
    page(c, FULL, H)
    for k, (letter, key, mol, turn, tilt, signs) in enumerate(FOUR):
        x, y = 1.65 + 3.3 * k, 2.6
        words(c, x - 1.35, 4.5, letter)
        chargemap(c, mol, charges(key), at=(x, y), turn=turn, tilt=tilt, scale=0.45, xyz=places(key), balls=False, signs=signs)
    strip(c, 4.6, 0.3, 4.0)
