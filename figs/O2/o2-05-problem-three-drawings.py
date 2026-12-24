"""O2, Chapter 5, fig:acy-problem-judge. Three drawings of ethanol and acetic acid in strong acid. One is right (B)."""

from _o2_05 import bent, corner, general, page, panel, words

from chb.figlib import FULL, figure

H = 1.95
XY = {1: (0.866, -0.5), 2: (0, 0), 3: (0, 1), 6: (0.866, 1.5), 4: (-0.866, -0.5), 7: (-1.75, 0.95), 9: (-2.5, 0.5), 10: (-3.2, 1.0)}
TOP = "[CH3:1][C:2](=[O+:3][H:6])[OH:4]"


@figure("o2-05-problem-three-drawings", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three drawings, each in acid. A: an ethoxide ion with a minus sign; an arrow goes from its lone pair to the carbon atom of acetic acid, and one from the C=O to its "
            "oxygen atom. B: acetic acid with a proton at the oxygen atom of C=O, and a neutral ethanol molecule; the same two arrows. C: the same molecules as in B, and an arrow "
            "that goes from the carbon atom to the oxygen atom of ethanol.")
def judge(c):
    page(c, FULL, H)
    for k, letter in enumerate("ABC"):
        x0 = 0.05 + 4.5 * k
        panel(c, x0, 0.1, x0 + 4.36, 4.85, "muted", 0.96)
        words(c, x0 + 0.3, 4.45, r"\textbf{" + letter + "}")
        corner(c, x0 + 4.24, 4.73, "acid")
        both = (((7,), (7, 2)), ((2, 3), (3,)))
        if letter == "A":
            smiles, pairs = "[CH3:1][C:2](=[O:3])[OH:4].[O-:7][CH2:9][CH3:10]", (3, 7)
            general(c, smiles, XY, x0 + 0.2, 2.1, bond=0.78, pairs=pairs, arrows=both, letters=(2,))
        else:
            smiles, pairs = TOP + ".[OH:7][CH2:9][CH3:10]", (3, 7)
            _, at = general(c, smiles, XY, x0 + 0.2, 2.1, bond=0.78, pairs=pairs, arrows=both if letter == "B" else (), letters=(2,))
            if letter == "C":
                p, q = at(2), at(7)
                bent(c, (p[0] - 0.22, p[1] + 0.02), (q[0] + 0.12, q[1] - 0.32), 0.3)
