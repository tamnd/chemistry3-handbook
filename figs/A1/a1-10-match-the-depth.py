"""A1, Chapter 10, fig:bee-match. Three positions of the right tube beside a known one. The web edition moves it."""

from _a1_10 import ANALYTE, BLUE, EDGE, STRUT, W, glass, halves, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"
MM, FLOOR, KNOWN, SHARE = 0.105, 1.2, 20.0, 1.6
PLACES = ((7.0, "too thin"), (12.5, "equal"), (20.0, "too thick"))
assert KNOWN / SHARE == 12.5


@figure("a1-10-match-the-depth", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three pairs of tubes with a blue liquid, seen from the side, with a round field above each. The left tube is 20 mm deep each time. The right one, with a stronger "
            "liquid, is 7, 12.5 and 20 mm deep. Only at 12.5 mm have both halves of the field the same blue.")
def match(c):
    page(c, FULL, 2.75)
    for k, (mm, words) in enumerate(PLACES):
        x = 2.25 + 4.48 * k
        for dx, deep, share in ((-0.7, KNOWN, 1.0), (0.7, mm, SHARE)):
            glass(c, x + dx, FLOOR, 1.0, 2.55, deep * MM, seen(BLUE, 20, share))
            c.text((x + dx, 0.75), STRUT + f"{deep:g} mm", color="ink" if dx < 0 else ANALYTE)
        halves(c, x, 5.35, 0.95, seen(BLUE, KNOWN), seen(BLUE, mm, SHARE))
        c.text((x, 0.22), STRUT + words, color="mutedtext")
        if k:
            c.segment((x - 2.24, 0.3), (x - 2.24, 6.5), color="light", width=0.7)
