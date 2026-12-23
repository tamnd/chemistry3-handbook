"""A1, Chapter 7, fig:edt-dye-lets-go. Eight magnesium ions and four molecules of dye, before, near and at the end."""

from _a1_05 import grid_places
from _a1_07 import BLUE, RED, STRUT, VIOLET, box, dye, flask, metal, page, ring

from chb.figlib import FULL, figure

COLOURS = "real"
STAGES = (("before the end", RED, 2, 2, 4), ("near the end", VIOLET, 6, 0, 2), ("at the end", BLUE, 8, 0, 0))      # closed claws, free ions, red dye
assert all(a + b + d == 8 for _, _, a, b, d in STAGES)


@figure("a1-07-dye-holds-then-lets-go", size=(FULL, 3.1), aspect="auto", kind="particles",
        alt="Three flasks with a crowd under each. Before the end the flask is red: 2 magnesium ions are free, 2 sit in claws and 4 on the dye. Near the end it is violet: 6 are in claws, and 2 of the 4 dye molecules still hold one. "
            "At the end it is blue: all 8 are in claws and the 4 dye molecules are free.")
def lets_go(c):
    page(c, FULL, 3.1)
    for k, (head, colour, closed, ions, red) in enumerate(STAGES):
        x0 = 0.1 + 4.52 * k
        flask(c, x0 + 2.1, 5.05, 1.95, colour)
        c.text((x0 + 2.1, 7.4), STRUT + head)
        box(c, x0, 1.2, x0 + 4.2, 4.7, fill="#FBFCFE")
        items = ["claw"] * closed + ["ion"] * ions + ["red"] * red + ["blue"] * (4 - red)
        for what, (x, y) in zip(items, grid_places(len(items), (x0 + 0.1, 1.25, x0 + 4.0, 4.55), seed=11 + k, shake=0.08), strict=True):
            if what == "claw":
                ring(c, x, y, 0.25, holds="Mg")
            elif what == "ion":
                metal(c, x, y, "Mg", 0.13)
            else:
                dye(c, x - 0.05, y - 0.05, 0.24, holds="Mg" if what == "red" else None)
    for x, words, what in ((0.4, "magnesium", 0), (3.0, "in a claw", 1), (5.8, "dye with magnesium", 2), (10.3, "dye without", 3)):
        if what == 0:
            metal(c, x, 0.4, "Mg", 0.13)
        elif what == 1:
            ring(c, x, 0.4, 0.25, holds="Mg")
        else:
            dye(c, x, 0.4, 0.22, holds="Mg" if what == 2 else None)
        c.text((x + (0.55 if what == 2 else 0.4), 0.4), STRUT + words, pos="right", gap=0, color="mutedtext")
