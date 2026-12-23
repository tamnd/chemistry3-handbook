"""A2, Chapter 8, fig:cpl-coins. Two neighbours, four cases, three places."""

from _a2_08 import FULL, GREY, PROTON, STRUT, figure, listener, neighbour, page

CASES = (((True, True), 0), ((True, False), 1), ((False, True), 1), ((False, False), 2))


@figure("a2-08-neighbours-as-coins", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Four rows. Each has the blue ring and two coins: up and up, up and down, down and up, down and down. Squares lead to three columns: one square "
            "in the left column for up and up, two in the middle column, one in the right column. Under the columns stand 1, 2 and 1.")
def coins(c):
    page(c, FULL, 2.9)
    x = (7.6, 9.4, 11.2)
    for k, (ups, col) in enumerate(CASES):
        y = 6.35 - 1.05 * k
        listener(c, 0.6, y, 0.33)
        neighbour(c, 1.75, y, ups[0], 0.33)
        neighbour(c, 2.65, y, ups[1], 0.33)
        c.text((3.3, y), STRUT + ("both add", "they cancel", "they cancel", "both take away")[k], pos="right", gap=0)
        c.arrow((6.05, y), (x[col] - 0.45, y), color=GREY, width=0.8)
        c.rounded_rect(x[col] - 0.3, y - 0.3, x[col] + 0.3, y + 0.3, 0.05, color=PROTON, width=1.0, fill="#DBE4FB")
        c.text((x[col], y), STRUT + "1", color=PROTON)
    c.segment((6.7, 1.75), (12.1, 1.75), color="ink", width=0.8)
    for a, n, words in zip(x, "121", ("one step up", "middle", "one step down"), strict=True):
        c.text((a, 1.35), STRUT + n, size="large", color=PROTON)
        c.text((a, 0.8), STRUT + words, color="mutedtext")
    c.text((0.3, 1.35), STRUT + "number of cases", pos="right", gap=0)
