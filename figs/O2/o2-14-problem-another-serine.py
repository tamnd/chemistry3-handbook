"""O2, Chapter 14, fig:ser-problem-lipase. A fat in the pocket of a lipase, before the first act."""

from _o2_14 import CENTRE, ENZYME, R3, body, general, lines, mark, page, serine, words

from chb.figlib import FULL, figure

H = 2.4


@figure("o2-14-problem-another-serine", size=(FULL, H), aspect="auto", kind="structure",
        alt="A violet enzyme with a wide pocket. In the pocket lies an ester: R, a teal carbon atom with its double-bonded oxygen atom, an oxygen atom and R prime. Below it the OH group of a "
            "serine stands on the floor, and beside it are named a histidine and an acid group.")
def lipase(c):
    page(c, FULL, H)
    body(c, [(1.6, 5.6), (3.3, 5.0), (3.9, 3.4), (5.0, 2.35), (7.4, 2.1), (9.6, 2.35), (10.6, 3.4), (11.1, 5.0), (12.6, 5.6), (13.0, 3.0), (12.0, 0.8), (7.2, 0.35), (2.4, 0.8), (1.3, 3.0)])
    _, at = general(c, "[CH3:1][C:2](=[O:3])[O:4][CH3:5]", {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5), 5: (2 * R3, 0)}, 6.75, 4.45, names={1: "R", 5: "R'"}, bond=0.85, anchor=2)
    mark(c, at(2), CENTRE, k=0.6)
    serine(c, 6.35, 2.65, 0.72)
    words(c, 5.75, 1.45, "serine", ENZYME)
    words(c, 8.1, 1.45, "histidine", ENZYME)
    words(c, 10.5, 1.45, "acid group", ENZYME)
    lines(c, 9.7, 4.85, ["the fat"], "ink", "center")
    words(c, 2.35, 3.2, "lipase", ENZYME)
