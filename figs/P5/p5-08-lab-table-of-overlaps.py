"""P5, Chapter 8, fig:fcp-lab-table. The sheet of the lab."""

from _p5_08 import FULL, GREY, W, figure, page, say, tint

H = 2.2


@figure("p5-08-lab-table-of-overlaps", size=(FULL, H), kind="drawing",
        alt="An empty table with the rows none, 2 squares, 4 squares and 7 squares, and the columns state 0 to state 5. In the first row 40 stands under state 0 and 0 under state 1. The fields of states 4 and 5 in the rows for 2 and 4 squares are grey, because nobody counts them. A last column has room for the largest state.")
def draw(c):
    page(c, FULL, H)
    x = [0.2, 2.6, 4.05, 5.5, 6.95, 8.4, 9.85, 11.3, 13.2]
    for k in range(6):
        say(c, (x[k + 1] + x[k + 2]) / 2, 5.0, f"state {k}", pos="center")
    say(c, (x[7] + x[8]) / 2, 5.0, "the largest", pos="center")
    say(c, 0.3, 5.0, "shift", color="mutedtext")
    for r, name in enumerate(("none", "2 squares", "4 squares", "7 squares")):
        y1 = 4.65 - 0.95 * r
        say(c, 0.3, y1 - 0.47, name)
        for k in range(7):
            grey = r in (1, 2) and k in (4, 5)
            c.polygon([(x[k + 1], y1 - 0.95), (x[k + 2], y1 - 0.95), (x[k + 2], y1), (x[k + 1], y1)], color=GREY, width=0.8, fill=tint(GREY, 0.7) if grey else None)
    say(c, (x[1] + x[2]) / 2, 4.18, "40", pos="center", size="normalsize")
    say(c, (x[2] + x[3]) / 2, 4.18, "0", pos="center", size="normalsize")
    say(c, 0.3, 0.4, "Squares under both curves, teal minus orange. The grey fields stay empty.", color="mutedtext")
