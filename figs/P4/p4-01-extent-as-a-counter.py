"""P4, Chapter 1, fig:rat-extent-as-a-counter. The counter of the turns: each turn takes one row of 1 acid and 3 soda."""

from _p4_01 import FORMED, FULL, USED, page, tint

from chb.figlib import figure

ROWS = 4


@figure("p4-01-extent-as-a-counter", size=(FULL, 2.35), kind="drawing",
        alt="Five columns for 0, 1, 2, 3 and 4 turns of the equation. A counter on top shows the number of turns. Below it are "
            "four rows, each with one square for the acid and three dots for the soda. Each turn changes one row into three "
            "brown dots of carbon dioxide. The numbers below go 4, 3, 2, 1, 0 for the acid, 12, 9, 6, 3, 0 for the soda and "
            "0, 3, 6, 9, 12 for the gas.")
def counter(c):
    page(c, FULL, 2.35)
    for n in range(ROWS + 1):
        x = 4.0 + 2.11 * n
        c.path([(x - 0.42, 5.12), (x + 0.42, 5.12), (x + 0.42, 5.78), (x - 0.42, 5.78)], closed=True, width=1.0, fill=tint("ink", 0.9))
        c.label((x, 5.45), str(n), pos="center")
        c.path([(x - 0.95, 1.92), (x + 0.95, 1.92), (x + 0.95, 4.86), (x - 0.95, 4.86)], closed=True, width=0.5, color="muted")
        for i in range(ROWS):
            y = 4.5 - 0.7 * i
            if i < n:
                for k in range(3):
                    c.circle((x - 0.13 + 0.38 * k, y), 0.145, n=36, color=FORMED, width=0.8, fill=FORMED)
            else:
                c.path([(x - 0.8, y - 0.16), (x - 0.48, y - 0.16), (x - 0.48, y + 0.16), (x - 0.8, y + 0.16)], closed=True,
                       color=USED, width=0.8, fill=USED)
                for k in range(3):
                    c.circle((x - 0.13 + 0.38 * k, y), 0.145, n=36, color=USED, width=1.0, fill="white")
        for y, value, colour in ((1.48, ROWS - n, USED), (0.92, 3 * (ROWS - n), USED), (0.36, 3 * n, FORMED)):
            c.label((x, y), str(value), pos="center", color=colour)
        if n:
            c.arrow((x - 1.13, 5.45), (x - 0.52, 5.45), color="muted")
    c.text((0.05, 5.45), "turns", pos="right", gap=0)
    for y, colour, sign, words in ((1.48, USED, "acid", "acid, 1 for a turn"), (0.92, USED, "soda", "soda, 3 for a turn"),
                                   (0.36, FORMED, "gas", "gas, 3 for a turn")):
        if sign == "acid":
            c.path([(0.05, y - 0.13), (0.31, y - 0.13), (0.31, y + 0.13), (0.05, y + 0.13)], closed=True, color=colour, width=0.8, fill=colour)
        else:
            c.circle((0.18, y), 0.13, n=36, color=colour, width=0.9, fill="white" if sign == "soda" else colour)
        c.text((0.42, y), words, pos="right", gap=0, color=colour)
