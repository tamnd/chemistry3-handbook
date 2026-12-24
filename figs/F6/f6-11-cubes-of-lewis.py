"""F6, Chapter 11, fig:irb-cubes. The cubes of 1916, drawn again: two chlorine atoms share an edge, two oxygen atoms share a face."""

from _f6_11 import FULL, GREEN, GREY, INK, RED, SLIP, SOURCE, arrow, bold, cube, figure, page, say

ALL = {a + b + d for a in "lr" for b in "du" for d in "fb"}
S = 1.35


def shared(c, at, names):
    for n in names:
        c.circle(at[n], 0.13, n=30, color=RED, fill=RED, width=0.8)


@figure("f6-11-cubes-of-lewis", size=(FULL, 2.95), aspect="auto", kind="structure",
        alt="Upper row: two single cubes with seven filled corners and one empty corner each, for two chlorine atoms, and then the two cubes joined at an edge, with two red electrons on the shared edge and all corners full. "
            "Lower row: two cubes with six filled corners each, for two oxygen atoms, and then the two cubes joined at a face, with four red electrons on the shared face.")
def cubes(c):
    page(c, FULL, 2.95)
    for y, name, holes, words in ((4.35, "Cl", ({"rub"}, {"ldf"}), "2 shared at an edge"), (0.75, "O", ({"rub", "rdf"}, {"luf", "ldb"}), "4 shared at a face")):
        cube(c, 0.5, y, S, ALL - holes[0], SOURCE, holes[0])
        cube(c, 3.6, y, S, ALL - holes[1], GREEN, holes[1])
        say(c, 0.25, y + 1.95, bold(name), pos="right", size="small")
        say(c, 3.35, y + 1.95, bold(name), pos="right", size="small")
        say(c, 1.55, y - 0.4, f"{8 - len(holes[0])} electrons")
        say(c, 4.65, y - 0.4, f"{8 - len(holes[1])} electrons")
        arrow(c, (6.0, y + 0.8), (7.0, y + 0.8), INK, 1.5)
    y = 3.95
    at = cube(c, 8.0 + 1.42 * S, y + 0.34 * S, S, ALL, GREEN)
    at = cube(c, 8.0, y, S, ALL, SOURCE)
    shared(c, at, ("rdb", "rub"))
    say(c, 12.05, y + 0.25, ["2 shared", "at an edge"], pos="right", color=RED)
    y = 0.75
    at = cube(c, 8.0 + S, y, S, ALL, GREEN)
    at = cube(c, 8.0, y, S, ALL, SOURCE)
    shared(c, at, ("rdf", "ruf", "rdb", "rub"))
    say(c, 11.6, y + 1.05, ["4 shared", "at a face"], pos="right", color=RED)
    say(c, 9.6, 0.35, "8 at each cube")
    c.circle((11.6, 6.95), 0.1, n=30, color=SLIP, fill="white", width=1.3)
    say(c, 11.8, 6.95, "empty", pos="right", color=SLIP)
