"""O1, Chapter 3, fig:whe-turn. Chloromethane, methanol and ethene, each from two sides, with the charges of data/O1/charges-o1."""

from _o1_03 import molecules, page, words
from _o1_charge import chargemap, charges, places, strip

from chb.figlib import FULL, figure

H = 3.35
SIX = [("chloromethane", molecules.structure("structures/chloromethane.yaml"), 90, 0, "from the side", -90, "at the carbon end"),
       ("methanol", molecules.structure("structures/methanol.yaml"), 90, 0, "from the side", 0, "at the carbon end"),
       ("ethene", molecules.structure("structures/ethene.yaml"), 0, 90, "from above", 0, "at its edge")]


@figure("o1-03-rich-and-poor-turn", size=(FULL, H), kind="structure",
        alt="Charge maps of three molecules from two sides. Chloromethane from the side is pale red round chlorine and blue at the other end, and at the carbon end one "
            "sees a round blue field with three hydrogens. Methanol from the side has a red place at oxygen and a blue one at its hydrogen, and at the carbon end "
            "it is pale blue. Ethene from above has a pale red middle, and at its edge it has pale blue fields at the hydrogens.")
def turned(c):
    page(c, FULL, H)
    for k, (name, mol, turn, tilt, one, tilt2, two) in enumerate(SIX):
        x = 2.3 + 4.4 * k
        turn2 = 0
        words(c, x, 8.05, name)
        for y, a, b, t in ((6.3, turn, tilt, one), (2.85, turn2, tilt2, two)):
            chargemap(c, mol, charges(name), at=(x, y), turn=a, tilt=b, scale=0.48, xyz=places(name))
            words(c, x, y - 1.62, t, "mutedtext")
    strip(c, 4.6, 0.25, 4.0)
