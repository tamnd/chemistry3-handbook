"""M2, Chapter 14, fig:flp-press. A pressed plate of cold quartz whose lower part is a twin. The counts are those of the moving figure press-and-charge."""

from _m2_14 import (
    BAD,
    COLD,
    FULL,
    MARK,
    SECOND,
    arrow,
    figure,
    page,
    say,
    tint,
)

ROWS = 10


def plate(c, x, twin):
    """Ten rows of arrows. In the lower ones, which belong to the twin, plus and minus have changed places."""
    y0, h, w = 1.35, 0.4, 1.25
    if twin < ROWS:
        c.polygon([(x - w, y0 + twin * h), (x + w, y0 + twin * h), (x + w, y0 + ROWS * h), (x - w, y0 + ROWS * h)], color="ink", width=0.9, fill=tint(COLD, 0.8))
    if twin:
        c.polygon([(x - w, y0), (x + w, y0), (x + w, y0 + twin * h), (x - w, y0 + twin * h)], color="ink", width=0.9, fill=tint(SECOND, 0.75))
    for j in range(ROWS):
        y, s, ink = y0 + (j + 0.5) * h, -1 if j < twin else 1, SECOND if j < twin else COLD
        arrow(c, (x - 0.55 * s, y), (x + 0.55 * s, y), ink, 1.3)
        say(c, x + 1.0 * s, y, "+")
        say(c, x - 1.0 * s, y, "\N{MINUS SIGN}")
    for s in (-1, 1):
        arrow(c, (x + s * 2.05, 3.35), (x + s * 1.45, 3.35), width=2.6)
    return ROWS - 2 * twin


@figure("m2-14-press-and-charge", size=(FULL, 2.6), kind="drawing",
        alt="Three plates pressed from the left and the right. In the first all ten arrows point to the right. In the second three of the ten belong to a twin and point to the left. In the third five point to each side. The sums are 100, 40 and 0 percent.")
def press(c):
    page(c, FULL, 2.6)
    for x, twin in ((2.25, 0), (6.75, 3), (11.25, 5)):
        left = plate(c, x, twin)
        say(c, x, 6.0, "no twin" if not twin else f"twin: {twin} rows of 10")
        if left:
            arrow(c, (x - 0.1 * left, 0.95), (x + 0.1 * left, 0.95), BAD, 2.6)
        else:
            c.circle((x, 0.95), 0.13, color=BAD, width=1.8, layer=MARK)
        say(c, x, 0.4, rf"{10 * left} \%", color=BAD)
