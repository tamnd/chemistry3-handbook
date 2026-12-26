"""A3, Chapter 1, fig:ins-half. Eight grey cards with equal steps of light, and eight with equal steps of the value."""

from _a3 import STRUT, page
from _a3_01 import grey, value
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a3-01-half-is-not-half", size=(FULL, 1.95), kind="drawing",
        alt="Two rows of eight grey cards from black to white. In the upper row the light grows in equal steps, and the second card is already a middle grey. In "
            "the lower row the value grows in equal steps, and the greys look evenly spaced.")
def half(c):
    page(c, FULL, 1.95)
    w = 1.3
    for y, words, unit in ((2.95, "equal steps of light", "percent of the light"), (0.45, "equal steps of the value", "value in the file")):
        c.text((0.1, y + 1.65), STRUT + words, pos="right", gap=0)
        c.text((13.36, y + 1.65), STRUT + unit, pos="left", gap=0, color="mutedtext")
        for k in range(8):
            v = value(k / 7) if y > 2 else 255 * k / 7
            a = 0.1 + k * (w + 0.123)
            c.polygon([(a, y), (a + w, y), (a + w, y + 1.25), (a, y + 1.25)], fill=grey(v), color="#6B7280", width=0.6)
            c.text((a + w / 2, y - 0.3), f"{100 * k / 7:.0f}" if y > 2 else f"{v:.0f}", color="mutedtext")
