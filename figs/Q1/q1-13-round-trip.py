"""Q1, Chapter 13, fig:scf-round-trip. Guess, build, solve, compare, and stop."""
from _q1_13 import BACK, FULL, GAIN, GREY, HEH, KINETIC, MAIN, ONE, PATH, SQUARE, TOTAL, TWO, at_first, box, lines, math, page, tint

from chb.figlib import figure


@figure("q1-13-round-trip", size=(FULL, 3.1), kind="drawing",
        alt="A flow chart. Guess leads to build, build to solve, and solve down to the question: is the new cloud the same as the old one? The answer no leads back to build. The answer yes leads down to stop. "
            "At the lower left four pairs of discs show the cloud of HeH plus round by round: the electrons at the helium are 1.844, then 1.567, 1.533 and 1.530.")
def circle(c):
    page(c, FULL, 3.1)
    box(c, 0.2, 5.75, 3.5, 7.6, r"\textbf{1  Guess}", "an orbital for", "each pair", color=GREY)
    box(c, 5.0, 5.75, 8.3, 7.6, r"\textbf{2  Build}", "clouds, then", "their push", color=KINETIC)
    box(c, 9.8, 5.75, 13.2, 7.6, r"\textbf{3  Solve}", "one electron", "in this push", color=ONE)
    box(c, 9.8, 2.6, 13.2, 4.45, r"\textbf{4  Compare}", "Is the new cloud", "the old one?", color=SQUARE)
    box(c, 9.8, 0.2, 13.2, 1.3, r"\textbf{5  Stop}", color=GAIN)
    for p, q in (((3.5, 6.68), (5.0, 6.68)), ((8.3, 6.68), (9.8, 6.68)), ((11.5, 5.75), (11.5, 4.45)), ((11.5, 2.6), (11.5, 1.3))):
        c.arrow(p, q, width=1.4)
    c.path([(9.8, 3.52), (6.65, 3.52), (6.65, 5.75)], width=1.4, arrow="->")
    c.text((8.9, 3.52), "no", pos="above")
    c.text((11.5, 1.95), "yes", pos="right", gap=6)
    lines(c, 9.65, 5.15, "new orbitals", pos="center", color="muted")
    lines(c, 6.4, 4.75, "the new cloud is", "the next guess", pos="left", color="muted")
    # the cloud, round by round: two discs whose areas are the numbers of electrons
    at_he = [at_first(HEH, p) for p in PATH[:4]]
    assert [round(x, 3) for x in at_he] == [1.844, 1.567, 1.533, 1.530]
    c.text((0.25, 3.05), "the cloud after each round", pos="right", gap=0, color="muted")
    for i, n in enumerate(at_he):
        x = 0.95 + 2.12 * i
        for p, share, colour in (((x, 1.75), n, ONE), ((x + 0.85, 1.75), 2 - n, TWO)):
            c.circle(p, 0.52 * math.sqrt(share / 2), color=colour, fill=tint(colour, 0.6), width=0.8, layer=BACK)
        c.circle((x, 1.75), 0.05, color=None, fill=TOTAL, layer=MAIN)
        c.circle((x + 0.85, 1.75), 0.05, color=None, fill=TOTAL, layer=MAIN)
        c.text((x + 0.2, 0.75), f"{n:.3f}")
    c.text((0.25, 0.25), "electrons at the helium", pos="right", gap=0, color="muted")
