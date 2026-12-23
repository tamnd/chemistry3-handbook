"""O1, Chapter 6, fig:mir-mix-pairs. Six pairs of drawings, in no order. What must you do to get from one to the other?"""

from _o1_05 import circle
from _o1_05 import CH3, H as HY
from _o1_05r import OUTWARD, UPRIGHT, draw_chair
from _o1_06 import mid, page, turned, words

from chb.figlib import FULL, figure, molecules

H = 3.6
BUTANE = ((CH3, HY, HY), (CH3, HY, HY))


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


@figure("o1-06-mixed-six-pairs", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six pairs. A: butane along its middle bond, with the methyl groups opposite and near. B: methylcyclohexane as a chair with the methyl "
            "group outward and as the other chair with it upright. C: 2-bromobutane with the bromine on a wedge and on a broken wedge. D: a ring of "
            "six with chlorine and methyl at neighbour corners, on opposite sides and on one side. E: butan-2-ol, drawn twice, once turned over. "
            "F: the trans and the cis form of but-2-ene.")
def six_pairs(c):
    page(c, FULL, H)
    for k, letter in enumerate("ABCDEF"):
        x, y = 0.35 + 6.8 * (k % 2), 7.65 - 3.05 * (k // 2)
        words(c, x, y + 0.95, letter, "accent")
        one, two = (x + 1.75, y), (x + 4.75, y)
        if letter == "A":
            circle(c, one, *BUTANE, 180)
            circle(c, two, *BUTANE, 60)
        elif letter == "B":
            draw_chair(c, one, {1: {"up": "CH3"}}, 0.72, 0, colors=(UPRIGHT, OUTWARD))
            draw_chair(c, two, {1: {"up": "CH3"}}, 0.72, 1, colors=(UPRIGHT, OUTWARD))
        else:
            mols = {"C": (record("2-bromobutane-r"), record("2-bromobutane-s")),
                    "D": (record("1-chloro-2-methylcyclohexane-1s2s"), record("1-chloro-2-methylcyclohexane-1s2r")),
                    "E": (record("butan-2-ol-r"), turned(record("butan-2-ol-r"), 0, flip=True)),
                    "F": (record("2e-but-2-ene"), record("2z-but-2-ene"))}[letter]
            for mol, p in zip(mols, (one, two), strict=True):
                mid(c, mol, *p, 0.7)
