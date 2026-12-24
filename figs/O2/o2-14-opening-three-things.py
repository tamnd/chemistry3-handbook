"""O2, Chapter 14, fig:ser-opening. A tablet, a mould and a dinner: three C=O groups that give up a partner and go to one small OH group."""

from _o2_14 import CENTRE, IN, OUT, dinner, floor, general, goes, mark, mould, page, serine, tablet, words

from chb.figlib import FULL, figure

H = 3.35
ESTER = ("[CH3:1][C:2](=[O:3])[O:4][CH3:5]", {1: (-0.866, -0.5), 2: (0, 0), 3: (0, 1), 4: (0.866, -0.5), 5: (1.732, 0)}, {5: "ring"})
RING = ("[CH2:1]1[C:2](=[O:3])[N:4]([CH3:6])[CH2:5]1", {1: (0, 1), 2: (0, 0), 3: (-0.707, -0.707), 4: (1, 0), 5: (1, 1), 6: (1.707, -0.707)}, {6: ""})
CHAIN = ("[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", {1: (-0.866, -0.5), 2: (0, 0), 3: (0, 1), 4: (0.866, -0.5), 5: (1.732, 0)}, {1: "R", 5: "R"})


@figure("o2-14-opening-three-things", size=(FULL, H), aspect="auto", kind="story",
        alt="Three things in a row: a white tablet, a round dish with a green mould and a clear ring round it, and a plate with beans and rice. Under each stands a small piece of a "
            "molecule with a C=O group: an ester, an amide in a ring of four atoms, and an amide in a chain. Three arrows lead from the three teal carbon atoms down to one small OH "
            "group in the middle, the side chain of a serine that stands on an enzyme.")
def opening(c):
    page(c, FULL, H)
    for x, draw, name, (smiles, xy, names) in ((2.35, tablet, "a tablet", ESTER), (6.73, mould, "a mould", RING), (11.1, dinner, "a dinner", CHAIN)):
        draw(c, x, 7.25)
        words(c, x, 6.05, name)
        _, at = general(c, smiles, xy, x - (0.35 if len(xy) == 6 else 0.3), 4.3 if len(xy) == 5 else 4.0, names=names, bond=0.72, anchor=2, colours={4: OUT})
        mark(c, at(2), CENTRE, k=0.6)
        goes(c, at(2) + ((0.5, -0.75) if x < 5 else (0.1, -0.6) if x < 9 else (-0.5, -0.75)), (6.45 if x < 5 else 6.75 if x < 9 else 7.35, 2.2 if 5 < x < 9 else 1.95), CENTRE, 1.1)
    floor(c, 4.6, 8.9, 0.85, 0.75, name="serine, on an enzyme")
    _, at = serine(c, 6.75, 1.5, 0.75, colours={6: IN})
    words(c, 9.15, 1.5, "one small OH group", IN, "right")
