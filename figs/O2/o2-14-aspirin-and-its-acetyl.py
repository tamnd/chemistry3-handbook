"""O2, Chapter 14, fig:ser-aspirin. Aspirin, taken apart at the bond between the acetyl group and the oxygen atom at the ring."""

from _o2_14 import CENTRE, OUT, general, goes, mark, page, panel, words

from chb.figlib import FULL, figure

H = 2.7
R3 = 0.866
RING = {4: (0, 0), 5: (0, -1), 6: (-R3, -1.5), 7: (-2 * R3, -1), 8: (-2 * R3, 0), 9: (-R3, 0.5), 10: (-R3, 1.5), 11: (-2 * R3, 2), 12: (0, 2), 3: (R3, 0.5)}
WHOLE = "[CH3:1][C:2](=[O:13])[O:3][C:4]1=[CH:5][CH:6]=[CH:7][CH:8]=[C:9]1[C:10](=[O:11])[OH:12]"
REST = "[OH:3][C:4]1=[CH:5][CH:6]=[CH:7][CH:8]=[C:9]1[C:10](=[O:11])[OH:12]"


@figure("o2-14-aspirin-and-its-acetyl", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: aspirin, a benzene ring with an acid group and beside it an ester whose carbon atom of the C=O is teal. A dashed brown line cuts the bond between this carbon atom and the "
            "oxygen atom at the ring. Two arrows lead to the two parts on the right: above the acetyl group, a C=O with a methyl group, and below salicylic acid with an OH group at the ring.")
def aspirin(c):
    page(c, FULL, H)
    b = 0.82
    _, at = general(c, WHOLE, RING | {2: (2 * R3, 0), 13: (2 * R3, -1), 1: (3 * R3, 0.5)}, 2.2, 3.15, bond=b, anchor=4, colours={3: OUT})
    mark(c, at(2), CENTRE, k=0.6)
    m = (at(2) + at(3)) / 2
    c.path([m + (-0.3, -0.5), m + (0.3, 0.5)], color=OUT, width=1.5, dash="dashed")
    words(c, 2.4, 0.45, "aspirin")
    goes(c, (5.0, 4.2), (6.5, 5.1), CENTRE, 1.1)
    goes(c, (5.0, 2.9), (6.5, 2.1), OUT, 1.1)
    panel(c, 6.8, 4.15, 13.25, 6.7, CENTRE, 0.93)
    _, bt = general(c, "[CH3:1][C:2](=[O:13])[CH3:3]", {1: (R3, -0.5), 2: (0, 0), 13: (0, 1), 3: (-R3, -0.5)}, 8.5, 5.3, names={3: ""}, bond=b, anchor=2)
    mark(c, bt(2), CENTRE, k=0.6)
    words(c, 10.0, 5.65, "acetyl group", CENTRE, "right")
    words(c, 10.0, 5.15, "changes its holder", pos="right")
    panel(c, 6.8, 0.15, 13.25, 3.95, OUT, 0.94)
    general(c, REST, RING, 8.85, 1.75, bond=0.74, anchor=4, colours={3: OUT}, h={3: "right"})
    words(c, 10.0, 2.95, "salicylic acid", OUT, "right")
    words(c, 10.0, 2.45, "stays behind", pos="right") if False else words(c, 10.4, 1.2, "stays behind", pos="right")
