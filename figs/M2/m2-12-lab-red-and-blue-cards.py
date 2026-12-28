"""The two boards of the lab at the start: two blocks, and thin stripes. The still boards have the numbers of the dice."""

from _m2_making import *

S = 0.84


def board(c, x, y, pattern, title):
    for j in range(6):
        words(c, x - 0.3, y + (5.5 - j) * S, str(j + 1), colour="mutedtext")
        for i, kind in enumerate(pattern):
            ink = ROSE if kind == "R" else BLUE
            c.rounded_rect(x + i * S + 0.05, y + (5 - j) * S + 0.05, x + (i + 1) * S - 0.05, y + (6 - j) * S - 0.05, 0.08, fill=tint(ink, 0.62), color=ink, width=1.0)
            words(c, x + (i + 0.5) * S, y + (5.5 - j) * S, kind)
    for i in range(1, 6):
        c.segment((x + i * S, y - 0.05), (x + i * S, y - 0.25), color=EDGE, width=1.0)
        words(c, x + i * S, y - 0.5, str(i), colour="mutedtext")
    words(c, x + 3 * S, y + 6 * S + 0.35, title)
    words(c, x - 0.95, y + 6 * S + 0.35, "row: first die", "right", "mutedtext")
    words(c, x + 3 * S, y - 1.0, "border: second die", colour="mutedtext")


@figure("m2-12-lab-red-and-blue-cards", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Two boards with six rows and six columns of cards. The left one has three columns with R and then three columns with B. The right one has columns R, B, R, B, R, B. The rows have the numbers 1 to 6 from the top, and the borders between the columns have the numbers 1 to 5.")
def boards(c):
    page(c, FULL, 2.85)
    board(c, 1.2, 1.4, "RRRBBB", "two blocks")
    board(c, 7.9, 1.4, "RBRBRB", "thin stripes")
