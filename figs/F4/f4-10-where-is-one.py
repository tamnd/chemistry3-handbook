"""F4, Chapter 10, fig:rin-where-is-one. Place 1 of benzoic acid and of pyridine-3-carboxylic acid."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import inside, places, tip
from _f4_ring import COUNT, MARK, MINUS, bonded, molecule, page

BENZOIC = molecules.structure("structures/benzoic-acid.yaml")
VITAMIN = molecules.structure("structures/nicotinic-acid.yaml")
WAYS = (bonded(BENZOIC, [4, 5, 6, 7, 8, 9]), bonded(VITAMIN, [8, 9, 4, 5, 6, 7]))
assert places(VITAMIN, WAYS[1]) == [1] and VITAMIN.atoms[1].symbol == "C" and 1 in VITAMIN._near(WAYS[1][2] - 1)
assert VITAMIN.formula == "C6H5NO2"


@figure("f4-10-where-is-one", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Two rings of six, each with a COOH group. In benzoic acid the carbon with the COOH group is number 1. In pyridine-3-carboxylic acid "
            "the nitrogen atom of the ring is number 1, and the carbon with the COOH group is number 3.")
def where_is_one(c):
    page(c, FULL, 2.0)
    d = molecule(c, tip(BENZOIC, 4, WAYS[0], 30), (3.0, 3.0), bond=0.95, around=WAYS[0])
    inside(c, d, {n: str(k) for k, n in enumerate(WAYS[0], 1)}, WAYS[0], {n: MINUS if n == 4 else "mutedtext" for n in WAYS[0]})
    c.text((3.2, 1.0), r"\strut \textbf{benzoic acid}", color=MARK)
    c.text((3.2, 0.45), r"\strut the acid makes the 1", color="mutedtext")
    flip = tip(VITAMIN, 4, WAYS[1], 30).xy[7][1] > tip(VITAMIN, 4, WAYS[1], 30, True).xy[7][1]
    d = molecule(c, tip(VITAMIN, 4, WAYS[1], 30, flip), (9.6, 3.0), bond=0.95, around=WAYS[1])
    inside(c, d, {n: str(k) for k, n in enumerate(WAYS[1], 1)}, WAYS[1],
           {n: {1: MINUS, 3: COUNT}.get(k, "mutedtext") for k, n in enumerate(WAYS[1], 1)})
    c.text((9.8, 1.0), r"\strut \textbf{pyridine-3-carboxylic acid}", color=MARK)
    c.text((9.8, 0.45), r"\strut nitrogen makes the 1, and the acid is at 3", color="mutedtext")
