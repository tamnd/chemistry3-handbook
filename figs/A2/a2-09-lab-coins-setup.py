"""A2, Chapter 9, fig:exh-lab-setup. The table of the coins game with its first rows, the coins, and the boxes for the crosses."""

from _a2_09 import FULL, GREY, STRUT, WRONG, cross, figure, page, tint

ROWS = ("LLLLLRRR", "RRRRRRRR", "LLLLLLLL")
COUNTS = [r.count("R") for r in ROWS]
assert COUNTS == [3, 8, 0]


@figure("a2-09-lab-coins-setup", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, a table with eight columns and the first four rows. Row 1 is L five times and then R three times, row 2 is all R, row 3 is all L, and row 4 is empty. "
            "Right, four coins for slow, two for middle and one for fast. Below, a row of boxes from 0 to 8 with one cross each above 0, 3 and 8.")
def setup(c):
    page(c, FULL, 3.0)
    d, x0, y0 = 0.72, 1.0, 6.4
    c.text((x0 + 4 * d, y0 + 0.75), STRUT + "slow: eight moments")
    c.text((x0 + 9 * d, y0 + 0.75), STRUT + "R")
    for i in range(4):
        y = y0 - i * d
        c.text((x0 - 0.35, y), STRUT + str(i + 1), color="mutedtext")
        for j in range(8):
            x = x0 + (j + 0.5) * d
            right = i < 3 and ROWS[i][j] == "R"
            c.polygon([(x - d / 2, y - d / 2), (x + d / 2, y - d / 2), (x + d / 2, y + d / 2), (x - d / 2, y + d / 2)], color=GREY, width=0.6,
                      fill=tint("#1D4ED8", 0.75) if right else "white")
            if i < 3:
                c.text((x, y), ROWS[i][j])
        if i < 3:
            c.text((x0 + 9 * d, y), str(COUNTS[i]), color=WRONG)
    for k, (name, n, share) in enumerate((("slow", 4, "1 of 16"), ("middle", 2, "1 of 4"), ("fast", 1, "1 of 2"))):
        y = y0 - 0.05 - 0.98 * k
        c.text((8.6, y), STRUT + name, pos="right", gap=0)
        for j in range(n):
            c.circle((10.15 + 0.52 * j, y), 0.23, color="ink", fill="#E5E7EB", width=0.8)
            c.circle((10.15 + 0.52 * j, y), 0.17, color=GREY, width=0.4)
        c.text((12.05, y), STRUT + share, pos="right", gap=0, color="mutedtext")
    c.text((8.6, y0 + 0.75), STRUT + "all heads: change the side", pos="right", gap=0)
    for m in range(9):
        x = 3.0 + 0.95 * m
        c.segment((x - 0.42, 1.25), (x + 0.42, 1.25), color="ink", width=0.9)
        c.text((x, 0.88), str(m))
        if m in COUNTS:
            cross(c, x, 1.62, 0.2)
    c.text((6.8, 0.32), STRUT + "how many R in the row", color="mutedtext")
    c.arrow((x0 + 9 * d, y0 - 2 * d - 0.45), (6.2, 2.2), color=GREY, width=0.9)
