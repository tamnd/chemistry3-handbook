"""A3, Chapter 1, fig:ins-lab-card. The card of the lab in its true size: eight fields, each 32 mm wide."""

from _a3 import STRUT, page
from _a3_01_lab import CARD, stripes
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a3-01-lab-stripes-card", size=(FULL, 2.95), kind="drawing",
        alt="A card with eight square fields in two rows. The upper row has the white shares 1, one quarter, five eighths and 0, and the lower row has three "
            "eighths, three quarters, one eighth and one half. Each field with stripes has eight black and eight white stripes, and a black and a white one together are 4 millimetres wide.")
def card(c):
    page(c, FULL, 2.95)
    for j, row in enumerate(CARD):
        y = 4.25 - 3.65 * j
        for k, (white, name) in enumerate(row):
            x = 0.1 + 3.35 * k
            stripes(c, x, y, 3.0, white)
            c.text((x + 1.6, y - 0.3), STRUT + name)
