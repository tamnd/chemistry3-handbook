"""F4, Chapter 11, fig:han-answer-tartaric. (2R,3R)-Tartaric acid as a cross and as a zigzag with wedges."""

from _f4_06 import cross
from _f4_11 import in_cross, letter, note, page
from _f4_skel import skeleton

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"


@figure("f4-11-answer-tartaric-two-ways", size=(WIDE, 2.0), aspect="auto", kind="structure",
        alt="Left, a cross with COOH above and below, the upper OH at the right and the lower OH at the left. Right, a zigzag of four carbon atoms "
            "with an OH on each of the two in the middle, one on a full and one on a broken wedge. Both show (2R,3R)-tartaric acid.")
def tartaric_two_ways(c):
    page(c, WIDE, 2.0)
    ways = ("right", "left")
    assert in_cross("OC(=O)C(O)C(O)C(=O)O", (2, 4, 6, 8), ways) == "RR"
    cross(c, (2.4, 3.35), [("H", "OH"), ("OH", "H")], "COOH", "COOH", arm=0.85, step=0.95, end=0.85, numbers=(2, 3))
    mol = molecules.structure("structures/tartaric-acid-2r3r.yaml")
    assert letter(mol, 4) + letter(mol, 6) == "RR"
    skeleton(c, mol, (8.0, 2.9), 0.85)
    note(c, (2.4, 0.35), "cross")
    note(c, (8.0, 0.35), "wedges")
