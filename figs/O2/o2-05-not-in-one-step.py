"""O2, Chapter 5, fig:acy-not-in-one-step. Two stories of one reaction: one act, or two moves with a middle. A dot marks heavy oxygen."""

from _o2_05 import CROSS, FLAT, IN, OUT, R3, general, heavy, lines, move, page, panel, words

from chb.figlib import FULL, figure, molecules

H = 3.05
ESTER = "[CH3:1][C:2](=[O:3])[O:4][CH3:5].[OH-:6]"
NEAR = FLAT | {6: (-1.55, 0.95)}
SAY = {1: "R", 5: "R"}


@figure("o2-05-not-in-one-step", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. The oxygen atom of the C=O has a filled dot, the mark of heavy oxygen. Upper row, one act: one arrow goes from OH to the carbon atom and one from "
            "the bond to OR; the C=O takes no part. Lower row, two moves: after move A there is a middle with four single bonds and the mark at the oxygen atom "
            "with a minus sign, and after move L the group OR is gone. A frame on the right asks: does the ester that is left over still have its mark?")
def stories(c):
    page(c, FULL, H)
    words(c, 0.15, 7.45, "Story 1: one act", pos="right")
    words(c, 0.15, 3.75, "Story 2: two moves", pos="right")
    ya, yb = 6.05, 2.0
    d, at = general(c, ESTER, NEAR, 0.2, ya, SAY, {4: OUT, 6: IN}, (6,), (((6,), (6, 2)), ((2, 4), (4,))))
    heavy(c, at(3))
    molecules.reaction_arrow(c, (4.0, ya), "->", 0.9)
    d, at = general(c, "[CH3:1][C:2](=[O:3])[OH:4]", FLAT, 5.35, ya, {1: "R"}, {4: IN})
    heavy(c, at(3))
    words(c, 7.75, ya - 0.2, "+")
    general(c, "[O-:4][CH3:5]", {4: (0, 0), 5: (R3, 0.5)}, 8.1, ya - 0.1, {5: "R"}, {4: OUT})
    d, at = general(c, ESTER, NEAR, 0.2, yb, SAY, {4: OUT, 6: IN}, (6,), (((6,), (6, 2)), ((2, 3), (3,))))
    heavy(c, at(3))
    molecules.reaction_arrow(c, (3.45, yb), "<=>", 0.75)
    move(c, "A", 3.82, yb + 0.55)
    d, at = general(c, "[CH3:1][C:2]([O-:3])([OH:6])[O:4][CH3:5]", CROSS, 4.4, yb, SAY, {4: OUT, 6: IN}, (3,), (((3,), (2, 3)), ((2, 4), (4,))), h={6: "right"})
    heavy(c, at(3), (-0.42, 0.02))
    molecules.reaction_arrow(c, (6.75, yb), "<=>", 0.75)
    move(c, "L", 7.12, yb + 0.55)
    d, at = general(c, "[CH3:1][C:2](=[O:3])[OH:6]", FLAT | {6: FLAT[4]}, 7.7, yb, {1: "R"}, {6: IN})
    heavy(c, at(3))
    panel(c, 10.35, 1.0, 13.35, 6.9, "accent", 0.95)
    lines(c, 11.85, 5.55, ("Stop before", "the end. Take", "the ester that", "is left over."))
    lines(c, 11.85, 2.55, ("Does it still", "have its mark?", "Decide for each", "of the stories."), "accent")
    heavy(c, (0.35, 0.3), (0, 0))
    words(c, 0.6, 0.3, "heavy oxygen", pos="right")
