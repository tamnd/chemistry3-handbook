"""F6, Chapter 10, fig:dye-paper. Eight people and groups of the chapter and the paper that we have from each."""

from _f6_10 import CREAM, FULL, GREY, SOFT, WOOD, bold, figure, page, rect, say

LEFT = (("George Perkin", ["two lines", "by his son"], 1), ("Thomas Perkin", ["some lines", "by his brother"], 2), ("Arthur Church", ["his own", "books"], 8), ("Robert Pullar", ["one letter in copy,", "one speech"], 3),
        ("printers in France", ["no name in", "our pages"], 0), ("Khosal Mundol", ["two sentences", "and a mark"], 1), ("Dinabandhu Mitra", ["a play,", "still read"], 6), ("Chika Kuroda", ["a doctor's", "thesis"], 6))


@figure("f6-10-what-paper-is-left", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Eight fields in two rows, each with a stack of sheets. George Perkin: two lines by his son, one sheet. Thomas Perkin: some lines by his brother. Arthur Church: his own books, the highest stack. Robert Pullar: one letter in copy and one speech. "
            "Printers in France: an empty dashed place. Khosal Mundol: two sentences and a mark, one sheet. Dinabandhu Mitra: a play. Chika Kuroda: a thesis.")
def paper_left(c):
    page(c, FULL, 3.1)
    for k, (name, words, n) in enumerate(LEFT):
        x, y = 1.7 + 3.35 * (k % 4), 5.75 - 3.95 * (k // 4)
        c.segment((x - 1.35, y - 0.05), (x + 1.35, y - 0.05), color=WOOD, width=2.2)
        if not n:
            rect(c, x - 0.8, y, x + 0.8, y + 0.55, GREY, "white", 1.1, dash="dashed")
        for i in range(n):
            d = 0.05 if i % 2 else -0.04
            rect(c, x - 0.8 + d, y + 0.17 * i, x + 0.8 + d, y + 0.17 * (i + 1), WOOD, CREAM, 0.7)
        say(c, x, y - 0.4, bold(name))
        say(c, x, y - 0.82, words, color=GREY)
    c.segment((0.1, 3.72), (13.35, 3.72), color=SOFT, width=0.6)
