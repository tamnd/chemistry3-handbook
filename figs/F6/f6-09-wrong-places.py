"""F6, Chapter 9, fig:crd-wrong-places. The sheet of 1869 with the eight cards that cry out, and where they went in the next years.

This is the still picture. The moving one is interactive/play-1869."""

from _f6_09 import FULL, INK, SLIP, SOFT, box, figure, page, place, say, sheet, tint

CHANGED, MOVED = ("In", "U", "Th", "Te"), ("Au", "Hg", "Tl", "Pb")
WIDE, GAP = 1.5, 0.4


def look(name):
    if name in CHANGED:
        return SLIP, tint(SLIP, 0.85), "solid"
    if name in MOVED:
        return INK, "#E5E7EB", "solid"
    return SOFT, "white", "solid"


@figure("f6-09-wrong-places", size=(FULL, 3.6), aspect="auto", kind="periodic-table",
        alt="The sheet of 1869 as boxes. Orange: indium 75.6 goes from the foot of the sheet to the line of boron and aluminium, where uranium was; uranium and thorium go to a new column at the right; tellurium stays. "
            "Black: gold goes to the line of copper and silver, mercury to that of zinc and cadmium, thallium to that of aluminium, lead to that of tin.")
def wrong(c):
    page(c, FULL, 3.6)
    at = sheet(c, 0.05, 8.85, look, w=WIDE, gap=GAP)
    half = WIDE / 2
    gutter = lambda j: at(0, j)[0] - (WIDE + GAP) / 2                 # the free strip on the left of a column
    foot = at(18, 0)[1] - 0.3
    for name, points in (("In", [(at(18, 2)[0], at(18, 2)[1] - 0.2), (at(18, 2)[0], foot), (gutter(4), foot), (gutter(4), at(8, 4)[1]), (at(8, 4)[0] - half, at(8, 4)[1])]),
                         ("U", [(at(8, 4)[0] + half, at(8, 4)[1]), (gutter(5) - 0.08, at(8, 4)[1]), (gutter(5) - 0.08, 8.92), (gutter(6) + 0.02, 8.92), (gutter(6) + 0.02, at(2, 5)[1]),
                                (gutter(6) + 0.35, at(2, 5)[1])]),
                         ("Th", [(at(18, 3)[0] + half, at(18, 3)[1]), (gutter(5) + 0.08, at(18, 3)[1]), (gutter(5) + 0.08, 9.05), (gutter(6) + 0.17, 9.05), (gutter(6) + 0.17, at(0, 5)[1]),
                                 (gutter(6) + 0.35, at(0, 5)[1])])):
        assert name in CHANGED
        c.path(points, color=SLIP, width=1.3, arrow="->")
    for line in (7, 9):
        box(c, at(line, 5)[0] - half, at(line, 5)[1] - 0.2, at(line, 5)[0] + half, at(line, 5)[1] + 0.2, INK, "white", 0.8, "dashed", r=0.05)
    for name, line, out in (("Au", 6, 0.62), ("Hg", 7, 0.3), ("Tl", 8, 0.62), ("Pb", 9, 0.95)):
        i, j = place(name)
        x, y, v = at(i, j)[0] + half, at(i, j)[1], at(line, j)[1]
        up = {"Au": (0.09, 0.1), "Hg": (-0.1, 0), "Tl": (0, -0.09), "Pb": (0, 0)}[name]
        y, v = y + up[0], v + up[1]
        c.path([(x, y), (x + out, y), (x + out, v), (x + 0.03, v)], color=INK, width=1.3, arrow="->")
    x = gutter(6) + 0.4
    say(c, x, at(0, 5)[1], "Th 232", pos="right", color=SLIP)
    say(c, x, at(2, 5)[1], "U 240", pos="right", color=SLIP)
    for k, (colour, words) in enumerate(((SLIP, ("orange: the weight", "was changed")), (INK, ("black: the weight stayed,", "the card moved")))):
        say(c, 0.1, 8.4 - 1.05 * k, list(words), pos="right", color=colour)
    say(c, gutter(5) + 0.2, at(11, 5)[1], "its place stays", pos="right", color=SLIP)
