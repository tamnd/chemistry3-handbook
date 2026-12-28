"""E3, Chapter 9, fig:nos-garlic. The store and the enzyme of garlic before and after the cut."""

from _e3_09 import (
    FULL,
    GREY,
    PROTEIN,
    SMELL,
    SUGAR,
    ball,
    figure,
    hexagon,
    math,
    page,
    panel,
    tint,
    words,
)

STORE = ((-2.2, 1.2), (-1.5, 0.6), (-1.0, 1.3), (-2.3, 0.0), (-1.6, -0.2), (-0.9, 0.2), (-2.1, -0.9), (-1.2, -1.0))
ENZYME = ((1.2, 0.9), (2.1, 0.1), (1.3, -0.8))


def enzyme(c, x, y, r=0.32):
    """An enzyme as a round body with a mouth to the left."""

    c.polygon([(x, y), *((x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(-145, 146, 10))], fill=tint(PROTEIN, 0.65), color=PROTEIN, width=1.2)


@figure("e3-09-garlic-two-rooms", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Left, before the cut: two rooms with a wall between them, eight pieces of the store in one and three bodies of the enzyme in the "
            "other. Right, after the cut: the wall is broken, the enzyme is among the store, and small balls of the smell fly up.")
def garlic(c):
    page(c, FULL, 2.55)
    for x, name in ((3.4, "before the cut"), (10.06, "after the cut")):
        panel(c, x - 3.2, 0.95, x + 3.2, 5.7, GREY, 0.97)
        words(c, x, 6.07, name)
    x, y = 3.4, 3.3
    for dx, dy in STORE:
        hexagon(c, x + dx, y + dy, 0.2)
    for dx, dy in ENZYME:
        enzyme(c, x + dx, y + dy)
    c.rounded_rect(x - 2.85, y - 1.6, x - 0.3, y + 1.8, 0.3, color=SUGAR, width=1.8)
    c.rounded_rect(x + 0.3, y - 1.6, x + 2.85, y + 1.8, 0.3, color=PROTEIN, width=1.8)
    words(c, x - 1.6, 0.5, "store: alliin", color=SUGAR)
    words(c, x + 1.6, 0.5, "enzyme", color=PROTEIN)
    x = 10.06
    for dx, dy in ((-2.4, 0.4), (-1.7, -1.0), (0.2, -1.1), (1.6, -1.2)):
        hexagon(c, x + dx, y + dy, 0.2)
    for dx, dy in ((-1.3, -0.1), (0.7, -0.2), (2.0, -0.4)):
        enzyme(c, x + dx, y + dy)
        hexagon(c, x + dx - 0.37, y + dy, 0.2)
    for color, pieces in ((SUGAR, (((-2.85, 0.9), (-2.85, -1.6), (-2.1, -1.6)), ((-1.2, -1.6), (-0.6, -1.6)), ((-2.85, 1.3), (-2.6, 1.6)))), (PROTEIN, (((2.85, 0.9), (2.85, -1.6), (2.2, -1.6)), ((1.1, -1.6), (0.5, -1.6)), ((2.85, 1.3), (2.6, 1.6))))):
        for p in pieces:
            c.path([(x + a, y + b) for a, b in p], color=color, width=1.8)
    for dx, dy in ((-1.6, 1.0), (-0.9, 1.6), (0.0, 0.9), (0.4, 1.8), (1.1, 1.2), (1.7, 1.9), (-0.3, 2.1)):
        ball(c, x + dx, y + dy, 0.1)
    words(c, x, 0.5, "allicin: the smell is new", color=SMELL)
