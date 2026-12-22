"""F3, Chapter 13, fig:con-three-views-ball. One ball of silicon: what you see, the cells in it, and the formula."""

from _f3_13 import AMOUNT, ATOMS, FIXED, READ, WIDE, shiny, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert f"{WIDE:.1f} {AMOUNT:.2f} {ATOMS:.2e}" == "93.7 35.75 2.15e+25"


@figure("f3-13-three-views-ball", size=(FULL, 2.4), panels=3, cols=3, kind="three-views",
        alt="Three pictures of one ball. What you see: a shining ball, 93.7 millimetres wide, that rests on three small feet. What the "
            "atoms do: a block of cubes with atoms, one cube marked, with its edge of 0.543 nanometres. What the symbols say: N is 8 V over "
            "a cubed, which is 2.15 times 10 to the 25.")
def three_views_ball(cs):
    see, atoms, says = ch.three_views(*cs)
    shiny(see, 5.0, 4.9, 2.7)
    for x in (3.4, 5.0, 6.6):
        y = 4.9 - (2.7 ** 2 - (x - 5) ** 2) ** 0.5
        see.polygon([(x - 0.28, 1.4), (x + 0.28, 1.4), (x + 0.12, y - 0.02), (x - 0.12, y - 0.02)], fill="muted", color="none", width=0)
    see.segment((2.2, 1.4), (7.8, 1.4), width=0.9)
    see.arrow((5.0, 8.15), (2.3, 8.15), width=0.7)
    see.arrow((5.0, 8.15), (7.7, 8.15), width=0.7)
    see.text((5.0, 8.65), "93.7 mm", pos="center")
    n, s, dx, dy = 3, 1.75, 0.75, 0.55
    for i in range(n):
        for j in range(n):
            mine = (i, j) == (0, 2)
            x, y = 1.0 + s * i, 1.4 + s * j
            atoms.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint(FIXED if mine else READ, 0.75 if mine else 0.88), color=READ, width=0.6)
    for i in range(n):
        x, y = 1.0 + s * i, 1.4 + s * n
        atoms.polygon([(x, y), (x + s, y), (x + s + dx, y + dy), (x + dx, y + dy)], fill=tint(FIXED if i == 0 else READ, 0.6 if i == 0 else 0.75), color=READ, width=0.6)
        x, y = 1.0 + s * n, 1.4 + s * i
        atoms.polygon([(x, y), (x + dx, y + dy), (x + dx, y + dy + s), (x, y + s)], fill=tint(READ, 0.65), color=READ, width=0.6)
    for i in range(n):
        for j in range(n):
            for p, q in ((0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)):
                atoms.point((1.0 + s * (i + p), 1.4 + s * (j + q)), color=FIXED if (i, j) == (0, 2) else READ, r=1.5)
    atoms.text((1.0, 8.15), "one cell, 0.543 nm wide", pos="right", gap=0, color=FIXED)
    says.label((5.0, 7.3), r"N = \frac{8\,V}{a_\mathrm{Si}^{\,3}}", pos="center", size="large")
    says.label((5.0, 4.6), r"= 2.15\times 10^{25}", pos="center")
    says.text((5.0, 2.9), "atoms in the ball,", pos="center")
    says.text((5.0, 2.1), "8 in each cell", pos="center")
