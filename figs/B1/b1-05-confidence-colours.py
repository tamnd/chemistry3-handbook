"""B1, Chapter 5, fig:fld-confidence. Ubiquitin (1UBQ) coloured by the spread B of its atoms, and the key for the score of a program."""

from _b1 import STRUT, page
from _b1_03 import bar
from _b1_05 import tube, ubiquitin
from chb.figlib import FULL, figure

COLOURS = "real"
INK = ("#1D4ED8", "#5BA3E0", "#E3B505", "#D9480F")
TURN, TILT, SCALE = 60, 0, 0.2


def step(b):
    """The colour of a residue for its B in square ångström."""
    return INK[0 if b < 10 else 1 if b < 20 else 2 if b < 30 else 3]


@figure("b1-05-confidence-colours", size=(FULL, 3.0), kind="molecule-3d",
        alt="Left: the path of ubiquitin. Most of it is dark or light blue, a few places are yellow, and the tail of five residues that stands away from the rest is orange. Right: two bars with four colours from blue at the top "
            "to orange at the bottom. The first is for the smearing in the crystal: below 10, 10 to 20, 20 to 30, above 30. The second is for the score of a program: above 80, 70 to 80, 50 to 70, below 50.")
def draw(c):
    page(c, FULL, 3.0)
    ca, _, _, b = ubiquitin()
    assert [k for k in range(1, 77) if b[k - 1] > 30] == [72, 73, 74, 75, 76]
    on = tube(c, ca, 3.7, 3.6, TURN, TILT, SCALE, width=4.2, each=[step(v) for v in b])
    p = on(ca[74])
    c.text((6.0, 6.9), STRUT + "the last five residues")
    c.segment((6.0, 6.65), p[:2], color="muted", width=0.7)
    for x, head, words in ((8.55, ("smeared out,", r"$B$ in \AA$^2$"), ("below 10", "10 to 20", "20 to 30", "above 30")), (11.0, ("score of a", "program"), ("above 80", "70 to 80", "50 to 70", "below 50"))):
        for k, w in enumerate(words):
            bar(c, x, 4.45 - 1.05 * k, 0.45, 1.05, color="white", fill=INK[k])
            c.text((x + 0.45, 4.97 - 1.05 * k), STRUT + w, pos="right", gap=4)
        for k, w in enumerate(head):
            c.text((x, 6.35 - 0.45 * k), w if "$" in w else STRUT + w, pos="right", gap=0, color="mutedtext")
    c.text((8.55, 0.85), STRUT + "blue: firm, or sure", pos="right", gap=0)
