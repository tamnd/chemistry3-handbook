"""I3, Chapter 2, the opening and Section 1: the row from vanadium to nickel. fig:ctn-opening, fig:ctn-sum, fig:ctn-zigzag, fig:ctn-vanadium,
fig:ctn-check-next-row."""

from _i3 import (
    BETWEEN,
    EDGE,
    EMPTY,
    GIFT,
    METAL,
    OTHER,
    SHORE,
    SOFT,
    bold,
    ce,
    cross,
    gift,
    guest,
    legend,
    own,
    page,
    panel,
    say,
)
from _i3_complex import FIVE, FOUR, SIX, cobalt_pair, draw, laid, seen, star
from _i3_numbers import GROUP, MANGANESE_PAIR

from chb.figlib import FULL, figure, tint

COLOURS = "real"
ROW = (("V", 6, "V(CO)6"), ("Cr", 6, "Cr(CO)6"), ("Mn", 5, "Mn2(CO)10"), ("Fe", 5, "Fe(CO)5"), ("Co", 4, "Co2(CO)8"), ("Ni", 4, "Ni(CO)4"))
PAIR = laid(MANGANESE_PAIR, (-1.0935, 0, -0.9545), (2.187, 0, 1.909), (0.12, -0.99, -0.14))


@figure("i3-02-opening-row-of-carbonyls", size=(FULL, 3.55), aspect="auto", kind="molecule-3d",
        alt="Six molecules of metals with carbon monoxide at one scale. Vanadium and chromium with six, two manganese atoms with ten, iron with five, two "
            "cobalt atoms with eight, nickel with four.")
def opening(c):
    page(c, FULL, 3.55)
    k = 0.5
    for x, y, name, mol, turn, tilt in (
            (2.05, 6.9, "V", star("V", SIX, 2.0), 28, 16), (5.75, 6.9, "Cr", star("Cr", SIX, 1.91), 28, 16), (10.6, 6.9, "Mn", PAIR, 32, 14),
            (2.05, 2.55, "Fe", star("Fe", FIVE, 1.82), 20, 14), (6.95, 2.55, "Co", cobalt_pair(), 24, 14), (11.55, 2.55, "Ni", star("Ni", FOUR, 1.82), 18, 10)):
        formula = {a: b for a, _, b in ROW}[name]
        draw(c, (x, y), mol, turn, tilt, k)
        say(c, x, y - 2.0, ce(formula))
        say(c, x, y - 2.42, f"group {GROUP[name]}", color="mutedtext")


@figure("i3-02-sum-that-fits-five", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A table with six rows of dots. The electrons of the metal are open dots, those of carbon monoxide filled. Vanadium comes to 17, the other five to 18. "
            "Manganese and cobalt take one electron from the other metal.")
def total(c):
    page(c, FULL, 2.05)
    legend(c, 0.35, 4.85, guests=True)
    h = 0.68
    for k, (m, n, name) in enumerate(ROW):
        y = 4.1 - k * h
        if k % 2 == 0:
            c.rounded_rect(0.1, y - h / 2, 13.4, y + h / 2, 0.06, color=None, fill=SOFT)
        say(c, 0.25, y, ce(name), pos="right")
        g, other = GROUP[m], m in ("Mn", "Co")
        own(c, 2.2, y, g)
        gift(c, 4.85, y, 2 * n)
        if other:
            guest(c, 8.05, y)
        words = f"${g} + {n} \\times 2" + (" + 1" if other else "") + f" = {g + 2 * n + other}$"
        say(c, 8.75, y, words, pos="right")
        if m == "V":
            say(c, 11.3, y, "one is missing", pos="right", color="mutedtext", size="footnotesize")
        if other:
            say(c, 11.3, y, "for one metal", pos="right", color="mutedtext", size="footnotesize")


@figure("i3-02-zigzag-of-the-row", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A graph of carbon monoxide for each metal atom against the group from 5 to 10. The points are 6, 6, 5, 5, 4, 4. Chromium, iron and nickel lie on a "
            "falling straight line, vanadium, manganese and cobalt half a step below it.")
def zigzag(c):
    page(c, FULL, 2.5)
    X, Y = lambda g: 1.9 + 1.75 * (g - 4.6), lambda n: 1.15 + 1.45 * (n - 3.6)
    c.arrow((X(4.6), Y(3.6)), (X(10.9), Y(3.6)), color="ink", width=1.0)
    c.arrow((X(4.6), Y(3.6)), (X(4.6), Y(7.0)), color="ink", width=1.0)
    for n in (4, 5, 6):
        c.segment((X(4.6), Y(n)), (X(10.7), Y(n)), color="light", width=0.6)
        say(c, X(4.6) - 0.2, Y(n), str(n), pos="left")
    for g in range(5, 11):
        c.segment((X(g), Y(3.6)), (X(g), Y(3.6) - 0.08), color="ink", width=0.9)
        say(c, X(g), Y(3.6) - 0.3, str(g))
    say(c, X(10.9), Y(3.6) - 0.72, "group of the metal", pos="left")
    say(c, X(4.6) + 0.2, Y(6.95), "carbon monoxide for each metal atom", pos="right")
    c.segment((X(5), Y(6.5)), (X(10.4), Y(3.8)), color=GIFT, width=1.4)
    say(c, X(8.35), Y(5.35), "the sum with 18: $(18 - g)/2$", pos="right", color=GIFT)
    for m, n, _ in ROW:
        g = GROUP[m]
        half = (18 - g) / 2
        if half != n:
            c.segment((X(g), Y(n) + 0.1), (X(g), Y(half)), color=OTHER if m != "V" else "mutedtext", width=1.0, dash="dashed")
        c.circle((X(g), Y(n)), 0.1, fill=BETWEEN if half == n else "white", color=BETWEEN if half == n else (OTHER if m != "V" else EDGE), width=1.6)
        say(c, X(g) + (0.0 if m != "V" else 0.0), Y(n) - 0.34, m)
    say(c, X(5) - 0.05, Y(n=5.42), "no pair", color="mutedtext", size="footnotesize")
    say(c, X(7), Y(4.45), "shares a pair", color=OTHER, size="footnotesize")
    say(c, X(9) - 0.55, Y(3.86) - 0.1, "shares a pair", color=OTHER, size="footnotesize", pos="left")


@figure("i3-02-vanadium-stands-out", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Three panels. Left manganese with five carbon monoxide and an empty place at the sixth corner. In the middle vanadium with six, and a second metal "
            "finds no place. Right the vanadium ion with one electron more.")
def vanadium(c):
    page(c, FULL, 2.45)
    for x0, title in ((0.1, ce("Mn(CO)5")), (4.55, ce("V(CO)6")), (9.0, ce("[V(CO)6]^-"))):
        panel(c, x0, 0.1, x0 + 4.35, 6.1, title)
    five = star("Mn", [w for w in SIX if w != (0, 1, 0)], 1.86)
    turn, tilt, k = 28, 16, 0.5
    draw(c, (1.95, 3.55), five, turn, tilt, k)
    q = seen((0, 2.9, 0), turn, tilt)
    hole = (1.95 + k * q[0], 3.55 + k * q[1])
    c.segment((1.95 + 0.3 * k * q[0], 3.55 + 0.3 * k * q[1]), hole, color=EMPTY, width=1.0, dash="dashed")
    c.circle(hole, 0.42, fill="white", color=EMPTY, width=1.2, dash="dashed")
    say(c, *hole, "room", size="footnotesize", color=EMPTY)
    say(c, 2.27, 1.1, "$7 + 10 = 17$")
    say(c, 2.27, 0.6, "a partner can come")
    draw(c, (6.72, 3.55), star("V", SIX, 2.0), turn, tilt, k)
    say(c, 6.72, 1.1, "$5 + 12 = 17$")
    say(c, 6.72, 0.6, "a partner would be the seventh")
    c.circle((8.45, 4.75), 0.24, fill="#CBD5E1", color=METAL, width=1.0)
    cross(c, 8.45, 4.75, 0.3)
    draw(c, (11.17, 3.55), star("V", SIX, 1.95), turn, tilt, k)
    say(c, 11.17, 1.1, "$5 + 12 + 1 = 18$")
    say(c, 11.17, 0.6, "one electron needs no room")


@figure("i3-02-check-next-row", size=(FULL, 1.75), aspect="auto", kind="periodic-table",
        alt="Two rows of the periodic table under the groups 6, 7 and 8. Above chromium, manganese and iron with their formulas. Below molybdenum, technetium and "
            "ruthenium with empty lines.")
def next_row(c):
    page(c, FULL, 1.75)
    for j, (g, up, name, low) in enumerate(((6, "Cr", "Cr(CO)6", "Mo"), (7, "Mn", "Mn2(CO)10", "Tc"), (8, "Fe", "Fe(CO)5", "Ru"))):
        x = 2.3 + 3.75 * j
        say(c, x + 1.75, 4.1, bold(f"group {g}"))
        for y, m, words in ((2.2, up, ce(name)), (0.4, low, r"\underline{\hspace{1.7cm}}")):
            c.rounded_rect(x, y, x + 3.5, y + 1.5, 0.08, color=SHORE, width=1.0, fill=tint(METAL, 0.92) if m == low else "white")
            say(c, x + 0.5, y + 0.75, bold(m), size="normalsize")
            say(c, x + 2.15, y + 0.75, words)
    say(c, 0.1, 2.95, "first row", pos="right", color="mutedtext")
    say(c, 0.1, 1.15, "next row", pos="right", color="mutedtext")
