"""E3, Chapter 7, fig:oil-peroxide-breaks. The weak bond between two oxygen atoms breaks in the middle, and each piece starts a wheel."""

from _e3_07 import FULL, GREY, INK, OXY, RAD, atom, bond, chain, figure, half, lines, oil, page, spin, words


@figure("e3-07-peroxide-breaks", size=(FULL, 2.45), aspect="auto", kind="mechanism",
        alt="Above, a hydroperoxide R-O-O-H with two half-headed arrows from the middle bond to its two oxygen atoms, and then the "
            "radicals RO and OH. Below, each radical takes a hydrogen atom from a chain RH and leaves a new radical R.")
def breaks(c):
    page(c, FULL, 2.45)
    y = 4.75
    for x, t in ((1.0, "R"), (2.0, "O"), (3.1, "O"), (4.1, "H")):
        atom(c, x, y, t, OXY if t == "O" else INK)
    bond(c, (1.0, y), (2.0, y), 1, 0.22)
    bond(c, (2.0, y), (3.1, y), 1, 0.22, color=RAD, width=1.8)
    bond(c, (3.1, y), (4.1, y), 1, 0.22)
    half(c, (2.5, y + 0.1), (2.05, y + 0.28), -0.22)
    half(c, (2.6, y + 0.1), (3.05, y + 0.28), 0.22)
    words(c, 2.55, y - 0.65, "197 kJ/mol", color="mutedtext")
    c.arrow((4.75, y), (5.75, y), color=INK)
    atom(c, 6.6, y, "RO")
    spin(c, 6.95, y)
    atom(c, 7.7, y, "+")
    spin(c, 8.4, y)
    atom(c, 8.8, y, "OH")
    words(c, 9.6, y, "one closed molecule,", pos="right")
    words(c, 9.6, y - 0.45, "two radicals", pos="right")
    for y, left, right in ((2.55, "RO", "ROH"), (1.25, "HO", "H_2O")):
        atom(c, 6.6, y, left)
        spin(c, 6.95, y)
        atom(c, 7.7, y, "+")
        atom(c, 8.5, y, "RH")
        c.arrow((9.1, y), (9.9, y), color=INK)
        atom(c, 10.75, y, right)
        atom(c, 11.6, y, "+")
        atom(c, 12.35, y, "R")
        spin(c, 12.63, y)
    lines(c, 3.3, 1.9, ("both take a hydrogen atom", "from an oil chain, and", "each starts a wheel"))
    c.arrow((6.6, 4.35), (6.6, 3.0), color=GREY)
    c.path([(8.7, 4.35), (8.7, 3.55), (6.0, 3.55), (6.0, 1.25), (6.2, 1.25)], color=GREY, width=0.8, arrow="->")
