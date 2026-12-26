"""O2, Chapter 8, fig:mic-sheet-full. The two dozen reactions with their words."""

from _o2_08 import FULL, figure, page
from _o2_sheet import sheet

H = 3.6


@figure("o2-08-sheet-full", size=(FULL, H), aspect="auto", kind="structure",
        alt="The same sheet with 24 places, now with the word of each one in coloured squares. 1: A. 2: A. 3: L A. 4: L A L. 5: A L. 6: A L H. 7: A L. 8: A. 9: A. 10: A L A. 11: A L with a star. 12 to 16: A L. "
            "17: H. 18: H E. 19: H E. 20: H L with a star at L. 21: H E L H. 22: E L with a star at E. 23: A. 24: H E.")
def full(c):
    page(c, FULL, H)
    sheet(c, words=True)
