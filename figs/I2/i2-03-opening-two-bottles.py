"""I2, Chapter 3, fig:cis-opening. A shelf with two bottles of the same formula and one empty place."""

from _i2_03 import GREEN, VIOLET, bottle, f, page, shelf, tint

from chb.figlib import FULL, figure

COLOURS = "real"
WOOD, INK, PAPER = "#8B5E34", "#6B3F12", "#F3E3C3"


@figure("i2-03-opening-two-bottles", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="An old cupboard with one shelf. On it stand two sealed tubes with crystals, one green and one violet. Both have the same formula on "
            "their paper: one cobalt, two en and two chloride in the bracket, and one chloride outside. The third place is an empty outline with "
            "a question mark.")
def opening_two_bottles(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.6, 0.15, 12.86, 7.2, 0.12, fill=tint(WOOD, 0.45), color=INK, width=1.4)
    c.rounded_rect(0.95, 0.5, 12.51, 6.85, 0.05, fill="#F8FAFC", color=INK, width=1.0)
    shelf(c, 0.95, 12.51, 1.95, 0.28)
    for k, (colour, word) in enumerate(((GREEN, "green"), (VIOLET, "violet"), (None, "the third?"))):
        x = 2.85 + 3.88 * k
        bottle(c, x, 1.97, colour, seed=k + 5, r=0.72, high=4.0, n=30)
        if colour:
            c.rounded_rect(x - 1.42, 3.95, x + 1.42, 4.75, 0.04, fill=PAPER, color="#B08D57", width=0.8)
            c.label((x, 4.35), f("[CoCl2(en)2]Cl"), pos="center", gap=0, color=INK)
        c.text((x, 1.08), r"\strut " + word, gap=0, color="ink" if colour else "mutedtext")
