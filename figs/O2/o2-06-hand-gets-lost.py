"""O2, Chapter 6, fig:alp-hand. (R)-2-Methylcyclohexan-1-one, its flat enolate, and the two ketones that come back."""

from _o2 import CENTRE, OUT, page
from _o2_01 import S3 as S
from _o2_01 import middle, say, shape
from _o2_06 import ENOL_INK, halo

from chb.figlib import FULL, figure, molecules

H = 3.1
ME, C2, HX, C3, C4, C5, C6, C1, O = (-2 * S, 1), (-S, 0.5), (-1.78, 0.12), (-S, -0.5), (0, -1), (S, -0.5), (S, 0.5), (0, 1), (0, 2)
R = shape("(R)-2-methylcyclohexan-1-one", "C[C@]1([H])CCCCC1=O", [ME, C2, HX, C3, C4, C5, C6, C1, O])
MIRROR = shape("(S)-2-methylcyclohexan-1-one", "C[C@@]1([H])CCCCC1=O", [ME, C2, HX, C3, C4, C5, C6, C1, O])
FLAT = shape("the enolate", "CC1=C([O-])CCCC1", [ME, C2, C1, O, C6, C5, C4, C3])


@figure("o2-06-hand-gets-lost", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, (R)-2-methylcyclohexan-1-one with the methyl group on a wedge and the H atom behind. In the middle the flat enolate with C=C at the same carbon atom and O minus. Two arrows go to the right, each with the words one half. "
            "The upper one, with the proton from behind, gives the (R) ketone again. The lower one, with the proton from the front, gives the (S) ketone, with the methyl group behind.")
def hand(c):
    page(c, FULL, H)
    b, y = 0.74, 4.0
    d = middle(c, R, 1.75, y, b)
    halo(c, d.atom(2), ENOL_INK, 0.22)
    say(c, 1.75, y - 1.9, r"\textbf{(\textit{R})}", ENOL_INK)
    molecules.reaction_arrow(c, (3.45, y - 0.2), "<=>", 0.9)
    d = middle(c, FLAT, 6.0, y, b)
    halo(c, d.atom(2), CENTRE, 0.22)
    say(c, 6.0, y - 1.9, "flat: no hand", CENTRE)
    for s, m, colour, words, name in ((1, R, ENOL_INK, "H from behind", "R"), (-1, MIRROR, OUT, "H from the front", "S")):
        yy = y + 1.95 * s - (0.1 if s == 1 else 0.05)
        c.path([(7.75, y - 0.1 + 0.25 * s), (9.75, y - 0.1 + 1.3 * s)], color=colour, width=1.2, arrow="->")
        say(c, 8.35 if s == 1 else 8.1, y - 0.1 + 1.45 * s, words, colour)
        say(c, 9.4, y - 0.1 + 0.42 * s, "one half", "mutedtext")
        d = middle(c, m, 11.2, yy, b)
        halo(c, d.atom(2), colour, 0.22)
        say(c, 12.75, yy, rf"\textbf{{(\textit{{{name}}})}}", colour)
