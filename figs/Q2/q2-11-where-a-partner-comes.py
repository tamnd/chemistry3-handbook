"""Q2, Chapter 11, fig:chg-partner. Two water molecules, far apart and near."""

from _q2_11 import FULL, GRADIENT, SMALL, WARN, atoms, colour_bar, look, np, page, wall_at, words

from chb.figlib import figure


@figure("q2-11-where-a-partner-comes", size=(FULL, 2.4), kind="three-views",
        alt="Left two water molecules far apart. A blue hydrogen end of one points to the red oxygen side of the other, and an arrow shows the pull. Right the same two so near that their "
            "walls touch, with a short bar between them and the words push of the clouds.")
def fig(c):
    page(c, FULL, 2.4)
    top, s = 200, 0.62
    a = atoms("water")
    h = np.array(a[1][1])
    along = h / np.linalg.norm(h)
    side = np.cross((1, 0, 0), along)
    giver = look(0, 0, (tuple(along), tuple(side), tuple(np.cross(along, side))))
    taker = look(35, 12, ((0, 0, 1), (0, 1, 0), (-1, 0, 0)))
    for x0, gap, name in ((0.2, 2.9, "far apart"), (7.6, 1.5, "near")):
        one, two = (x0 + 1.2, 3.4), (x0 + 1.2 + (2.55 if gap < 2 else 4.0), 3.4)
        wall_at(c, "water", one, s, giver, top)
        wall_at(c, "water", two, s, taker, top)
        if gap > 2:
            c.arrow((one[0] + 1.45, 4.9), (one[0] + 2.5, 4.9), color=GRADIENT, width=1.6)
            words(c, (one[0] + two[0]) / 2, 5.45, "the potential pulls and turns")
        else:
            c.arrow((one[0] + 1.55, 4.9), (one[0] + 0.6, 4.9), color=WARN, width=1.6)
            c.arrow((one[0] + 1.65, 4.9), (one[0] + 2.6, 4.9), color=WARN, width=1.6)
            words(c, (one[0] + two[0]) / 2, 5.45, "the clouds push")
        words(c, (one[0] + two[0]) / 2, 1.5, name)
    colour_bar(c, 4.25, 0.5, 4.6, top)
    words(c, 9.1, 0.62, "kJ/mol for one $e$", pos="right", size=SMALL)
