"""E3, Chapter 7, fig:oil-double-bond-moves. The middle piece of linoleic acid before and after one turn of the wheel."""

from _e3_07 import FAT_LIGHT, FULL, H, INK, OXY, atom, bond, draw, figure, flat, page, patch, words


@figure("e3-07-double-bond-moves", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Left, a piece of the chain with double bonds from carbon 9 to 10 and from 12 to 13, and a CH2 group between them. "
            "Right, after one turn, the double bonds go from 9 to 10 and from 11 to 12, and carbon 13 has an OOH group.")
def moves(c):
    page(c, FULL, 1.85)
    xy = flat([-90, -30, 30, -30, 30, 90])
    xy[8] = (xy[6][0] + H, xy[6][1] - 0.5)
    xy[9] = (xy[8][0] + H, xy[8][1] + 0.5)
    before = draw(c, "[CH3:1][CH:2]=[CH:3][CH2:4][CH:5]=[CH:6][CH3:7]", xy, 0.8, 3.9, bond=0.92)[1]
    after = draw(c, "[CH3:1][CH:2]=[CH:3][CH:4]=[CH:5][CH:6]([CH3:7])[O:8][OH:9]", xy, 7.6, 3.9, bond=0.92)[1]
    patch(c, before(4), FAT_LIGHT, 0.3, 0.0)
    for at in (before, after):
        for m, name in ((2, "9"), (3, "10"), (4, "11"), (5, "12"), (6, "13")):
            q = at(m)
            words(c, q[0] - (0.28 if m == 2 else 0) + (0.3 if m == 6 and at is before else 0), q[1] + ((0.5 if at is before else 0.36) if m == 4 else -0.36 if m in (3, 5) else -0.2 if m == 2 or at is before else -0.42), name, color="mutedtext")
    c.arrow((5.0, 2.9), (6.75, 2.9), color=INK)
    atom(c, 5.85, 3.3, "+O_2", OXY)
    words(c, 5.85, 2.5, "one turn", color="mutedtext")
    words(c, 2.4, 0.75, r"a CH\textsubscript{2} group between them")
    words(c, 9.4, 0.75, "two neighbours")
