"""O3, Chapter 9, fig:cuh-paper-lab-sheet. An empty table for the rounds of the game."""

from _o3_09 import GREY, page, say

from chb.figlib import FULL, figure


@figure("o3-09-paper-lab-sheet", size=(FULL, 1.75), kind="drawing",
        alt="An empty table. The columns are the start and the rounds 1 to 14. The rows are: left through A, left through B, still inside. "
            "In the column of the start stand 0, 0 and 20.")
def views(c):
    page(c, FULL, 1.75)
    rows = ("left through A", "left through B", "still inside")
    x0, y1, first, cell, high = 0.15, 3.95, 2.7, 0.69, 0.75
    for i in range(5):
        c.segment((x0, y1 - high * i), (x0 + first + 15 * cell, y1 - high * i), color=GREY, width=0.8)
    c.segment((x0, y1), (x0, y1 - 4 * high), color=GREY, width=0.8)
    for k in range(16):
        c.segment((x0 + first + cell * k, y1), (x0 + first + cell * k, y1 - 4 * high), color=GREY, width=0.8)
    say(c, x0 + 0.15, y1 - high / 2, "round", pos="right", color="mutedtext")
    for k in range(15):
        say(c, x0 + first + cell * (k + 0.5), y1 - high / 2, r"\scriptsize start" if k == 0 else str(k), color="mutedtext")
    for i, t in enumerate(rows):
        y = y1 - high * (i + 1.5)
        say(c, x0 + 0.15, y, t, pos="right")
        say(c, x0 + first + cell / 2, y, ("0", "0", "20")[i])
    for x, words in ((x0, "Sum, through A:"), (x0 + 5.0, "through B:")):
        say(c, x, 0.4, words, pos="right")
    c.segment((3.1, 0.25), (4.7, 0.25), color=GREY, width=0.8)
    c.segment((7.2, 0.25), (8.8, 0.25), color=GREY, width=0.8)
    say(c, 9.7, 0.4, "All: 20", pos="right")
