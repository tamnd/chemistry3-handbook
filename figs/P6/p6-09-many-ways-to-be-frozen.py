"""P6, Chapter 9, fig:lef-frozen. Sixteen of the 148 good sheets of nine molecules, taken by random numbers."""

from _p6_09 import FULL, SHEETS, WAY, all_sheets, draw_sheet, page, random
from chb.figlib import figure


@figure("p6-09-many-ways-to-be-frozen", size=(FULL, 1.75), kind="drawing",
        alt="Two rows of eight small sheets of nine points with arrows. At each point two arrows go out and two come in. No two sheets are "
            "the same.")
def f(c):
    page(c, FULL, 1.75)
    sheets = all_sheets(3, 3)
    assert len(sheets) == SHEETS[9] == 148
    chosen = random.Random(9).sample(sheets, 16)
    for i, (right, down) in enumerate(chosen):
        draw_sheet(c, 0.44 + 1.68 * (i % 8), 4.0 - 2.15 * (i // 8), right, down, 0.47, stub=0.52, r=0.04, color=WAY, width=0.8, pale=False)
