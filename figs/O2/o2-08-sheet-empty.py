"""O2, Chapter 8, fig:mic-sheet-empty. The two dozen reactions with an empty box in the place of the word."""

from _o2_08 import FULL, figure, page
from _o2_sheet import sheet

H = 3.6


@figure("o2-08-sheet-empty", size=(FULL, H), aspect="auto", kind="structure",
        alt="A sheet with 24 numbered places in three columns of eight. Each place has a start and a partner in its first line, and an arrow, a product and an empty yellow box in its second line. Left are the places 1 to 8, from aldehyde and water to hydride and ketone; "
            "in the middle 9 to 16, from a carbon-metal reagent to amide and water; right 17 to 24, from ketone and enol to diester, base and enone.")
def empty(c):
    page(c, FULL, H)
    sheet(c, words=False)
