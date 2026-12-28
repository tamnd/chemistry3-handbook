"""M3, Chapter 14, fig:las-milestone-sheet. The empty sheet of the milestone, eight rows."""

from _m3_14 import FULL, GREY, PULL, RIGHT, figure, page, rect, says, tint, words

ROWS = ("What does it do?", "What is fixed?", "The aim", "What is free?", "How long, and what then?", "My numbers, with units", "Compared with", "What I do not know")


@figure("m3-14-milestone-sheet", size=(FULL, 3.4), kind="drawing", aspect="auto",
        alt="An empty sheet with eight rows: what does it do, what is fixed, the aim, what is free, how long and what then, my numbers with units, compared with, what I do not know.")
def sheet(c):
    page(c, FULL, 3.4)
    rect(c, 0.3, 0.75, 13.1, 8.4, colour=GREY, fill="white", width=1.1)
    c.segment((0.3, 7.55), (13.1, 7.55), color=GREY, width=1.0)
    words(c, 0.6, 7.95, "Part:", pos="right", gap=0)
    words(c, 7.0, 7.95, "I choose:", pos="right", gap=0)
    for k, what in enumerate(ROWS):
        y0 = 7.55 - 0.85 * (k + 1)
        ink = GREY if k < 4 else RIGHT if k == 4 else PULL
        rect(c, 0.3, y0, 5.2, y0 + 0.85, colour="light", fill=tint(ink, 0.9), width=0.7)
        words(c, 0.6, y0 + 0.42, what, pos="right", gap=0)
        c.segment((0.3, y0), (13.1, y0), color=GREY, width=0.6)
    c.segment((5.2, 0.75), (5.2, 7.55), color=GREY, width=0.8)
    says(c, 13.1, 0.35, "drawn, a sheet to copy")
