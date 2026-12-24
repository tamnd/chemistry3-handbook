"""A1, Chapter 7, fig:edt-blocked. Two flasks after the end: a dye that has let go, and a dye that is blocked."""

from _a1_05 import grid_places
from _a1_07 import BLUE, RED, STRUT, box, dye, flask, page, ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a1-07-blocked-dye", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Two flasks after the end. Left, a blue flask: six closed claws, four free claws and three molecules of dye without a metal. Right, a red flask: six closed claws, four free claws, and three molecules of dye that hold another metal.")
def blocked(c):
    page(c, FULL, 2.3)
    for k, (colour, holds, foot) in enumerate(((BLUE, None, "the dye has let go"), (RED, "Al", "the dye is blocked"))):
        x0 = 0.1 + 6.8 * k
        flask(c, x0 + 1.05, 1.9, 2.3, colour)
        box(c, x0 + 2.3, 1.1, x0 + 6.45, 5.05, fill="#FBFCFE")
        c.text((x0 + 3.3, 5.45), STRUT + foot)
        items = ["closed"] * 6 + ["free"] * 4 + ["dye"] * 3
        for i, (what, (x, y)) in enumerate(zip(items, grid_places(13, (x0 + 2.4, 1.15, x0 + 6.3, 4.95), seed=5, shake=0.07), strict=True)):
            if what == "dye":
                dye(c, x - 0.05, y - 0.05, 0.24, holds=holds)
            else:
                ring(c, x, y, 0.25, holds="Mg" if what == "closed" else None, turn=40 + 80 * i)
    for x, words, what in ((0.4, "magnesium in a claw", 0), (4.65, "free claw", 1), (7.1, "dye", 2), (9.5, "dye with another metal", 3)):
        if what < 2:
            ring(c, x, 0.42, 0.25, holds=None if what else "Mg")
        else:
            dye(c, x, 0.42, 0.22, holds="Al" if what == 3 else None)
        c.text((x + (0.55 if what == 3 else 0.4), 0.42), STRUT + words, pos="right", gap=0, color="mutedtext")
