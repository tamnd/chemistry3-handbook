"""F1, Chapter 9, fig:eig-each-bond. The idea of one tone for each bond, beside the motions that carbon dioxide has."""

from _f1_09 import ANTI, BEND, CARBON, FIRST, KEEP, M_C, M_O, OTHER, SECOND, SYM, co2

from chb.figlib import FULL, elements, figure

COLOURS = "real"


@figure("f1-09-each-bond-its-tone", size=(FULL, 2.5), panels=2, kind="drawing",
        alt="Left, the idea: two carbon dioxide molecules, in the first only the left bond is marked, in the second only the right one, each "
            "with a question mark instead of a number. Right, the molecule: three motions of all its atoms, both bonds together at 1,333, "
            "one long and one short at 2,349, and the bend at 667 reciprocal centimetres.")
def each_bond(*cs):
    a, b = cs
    a.fixed = b.fixed = 1.0
    for y, side, k in ((1.8, -1, FIRST), (0.2, 1, SECOND)):
        x = side * 0.72
        a.region([(x - 0.42, y - 0.24), (x + 0.42, y - 0.24), (x + 0.42, y + 0.24), (x - 0.42, y + 0.24)], color=k, k=0.6)
        co2(a, 0, y, (0, 0, 0), gap=1.45, scale=0.9)
        a.arrow((x, y + 0.45), (x + 0.42, y + 0.45), color=k, width=1.4)
        a.arrow((x, y + 0.45), (x - 0.42, y + 0.45), color=k, width=1.4)
        a.text((2.0, y), "?", pos="right", gap=0, color=k)
    a.view(-2.1, 2.6, -0.65, 2.9)
    a.caption = "the idea: a number for each bond"
    for y, moves, n in ((2.2, (-1, 0, 1), SYM), (1.1, (-0.55, -0.55 * CARBON, -0.55), ANTI)):
        co2(b, 0, y, (0, 0, 0), gap=1.45, scale=0.9)
        for x, v in zip((-1.45, 0, 1.45), moves, strict=True):
            if v:
                b.arrow((x - 0.25 * v, y + 0.44), (x + 0.25 * v, y + 0.44), color=KEEP if n == SYM else OTHER, width=1.4)
        b.text((2.0, y), f"{n:,}", pos="right", gap=0, color=KEEP if n == SYM else OTHER)
    for x in (-0.72, 0.72):
        for dy in (-0.06, 0.06):
            b.path([(x - 0.44, dy - 0.1), (x + 0.44, dy - 0.1)], color="ink", width=1.0)
    for x, s in ((-1.45, "O"), (0, "C"), (1.45, "O")):
        elements.atom(b, (x, -0.1), s, 0.27, "symbol")
        v = 0.4 if s == "C" else -0.4 * M_C / (2 * M_O) * 1.6
        w = 0.33 if v > 0 else -0.33
        b.arrow((x, -0.1 + w), (x, -0.1 + w + v), color="muted", width=1.4)
    b.text((2.0, -0.1), f"{BEND}", pos="right", gap=0, color="muted")
    b.view(-2.1, 3.0, -0.75, 2.9)
    b.caption = "the molecule: a number for each motion (cm⁻¹)"
