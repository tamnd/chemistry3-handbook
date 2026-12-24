"""F7, Chapter 10, fig:cmb-summary. The way from the clouds of the atoms to the levels, for ammonia."""

from _f7_10 import DARK, HYDROGEN, MIRROR, TURN, beads, page, row, shelf, small, small_row, tie, total

from chb.figlib import FULL, figure


@figure("f7-10-summary-same-row", size=(FULL, 2.6), kind="drawing",
        alt="Three steps for the hydrogen atoms of ammonia. First: one cloud, 1, 0, 0. Second: all moves, times the characters, added; this gives the pattern 1, 1, 1 for the row A1 and the pattern 2, minus 1, minus 1 with a partner 0, 1, minus 1 for E. Third: levels of the atom at the left and of the patterns at the right. Lines join only a1 with a1 and e with e.")
def way(c):
    page(c, FULL, 2.6)
    one, two = small(total("C3v", HYDROGEN, "A1")), small(total("C3v", HYDROGEN, "E"))
    assert one == (1, 1, 1) and two == (2, -1, -1)
    for x, words in ((1.35, "one cloud"), (5.75, "do all moves, multiply, add"), (11.1, "join equal rows")):
        c.text((x, 6.3), words)
    beads(c, (1.35, 3.3), 0.8, (1, 0, 0), big=0.34, top=1, start=90)
    for y, name, ink, sets in ((4.75, "A1", TURN, [one]), (1.75, "E", MIRROR, [two, (0, 1, -1)])):
        c.arrow((2.6, 3.3 + (0.35 if y > 3 else -0.35)), (3.75, y - (0.3 if y > 3 else -0.3)), color=ink, width=1.4)
        c.label((3.05, y + (-0.1 if y > 3 else 0.1)), row(name), pos="center", color=ink)
        for j, values in enumerate(sets):
            beads(c, (4.9 + 2.15 * j, y - 0.1), 0.72, values, big=0.34, top=2, start=90, size="footnotesize")
    own = {"A1": (3.9, 1, 0.5, 0), "E": (3.2, 2, 1.0, 0)}
    far = {"A1": (3.3, 1, 0.5, 0), "E": (2.7, 2, 1.0, 0)}
    for name, ink, low, high in (("A1", TURN, 1.5, 5.3), ("E", MIRROR, 1.95, 4.75)):
        h, many, w, _ = own[name]
        g = far[name][0]
        a = shelf(c, 9.4 - w, h, w, small_row(name), many=many, side="left", color=ink)[1]
        b = shelf(c, 12.4, g, w, "", many=many, color=ink)[0]
        for level in (low, high):
            p, q = shelf(c, 10.9 - w / 2, level, w, many=many, color=ink)
            tie(c, a, p, color=ink)
            tie(c, q, b, color=ink)
    for x, word in ((8.9, "middle"), (10.9, "molecule"), (12.9, "outer")):
        c.text((x, 0.65), word, size="small", color=DARK)
    for x in (8.9, 12.9):
        c.text((x, 0.2), "atom" if x < 10 else "atoms", size="small", color=DARK)
