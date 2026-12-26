"""O2, Chapter 14, fig:ser-flat. One peptide link in two drawings. The pair of the nitrogen atom goes to the C=O and back."""

from _o2_14 import CENTRE, FILL, general, page, smooth, tint, words

from chb.figlib import FULL, figure

H = 2.2
XY = {1: (-0.866, -0.5), 2: (0, 0), 3: (0, 1), 4: (0.866, -0.5), 5: (1.732, 0), 6: (0.866, -1.5), 7: (-0.866, -1.4), 8: (1.732, 1.0)}
ONE = "[CH2:1]([CH3:7])[C:2](=[O:3])[N:4]([H:6])[CH2:5][CH3:8]"
TWO = "[CH2:1]([CH3:7])[C:2]([O-:3])=[N+:4]([H:6])[CH2:5][CH3:8]"


@figure("o2-14-why-it-is-flat", size=(FULL, H), aspect="auto", kind="structure",
        alt="One link of a chain in two drawings with a double-headed arrow between them. Left: C=O with a single bond to a nitrogen atom that has a lone pair, and two curved arrows. "
            "Right: O with a minus, and a double bond between carbon and nitrogen with a plus. In both a coloured plate lies behind six atoms: O, C, N, H and the two carbon atoms "
            "with the side chains R.")
def flat(c):
    page(c, FULL, H)
    b = 1.12
    for x, smiles, say in ((2.2, ONE, dict(pairs=(4,), arrows=(((4,), (4, 2)), ((2, 3), (3,))))), (9.4, TWO, {})):
        d, at = general(c, smiles, XY, x, 3.15, names={7: "R", 8: "R"}, bond=b, anchor=2, letters=(1, 5), h={1: "left", 5: "right"}, **say)
        p = smooth([(-1.55, -0.6), (-1.1, 0.35), (-0.2, 1.35), (0.75, 1.2), (2.1, 0.55), (2.35, -0.1), (1.6, -1.3), (0.75, -1.8), (-0.2, -1.4), (-1.3, -1.0), (-1.55, -0.6), (-1.1, 0.35)])[:-10]
        c.polygon([(x + b * u, 3.15 + b * v) for u, v in p], fill=tint(CENTRE, 0.82), color=CENTRE, width=0.8, layer=FILL)
    c.path([(5.3, 3.0), (6.7, 3.0)], color="ink", width=1.1, arrow="<->")
    words(c, 6.0, 2.55, "one molecule")
    words(c, 6.73, 0.35, "the coloured plate holds six atoms", CENTRE)
