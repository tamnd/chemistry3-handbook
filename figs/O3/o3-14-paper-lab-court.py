"""O3, Chapter 14: paper lab court."""

from _o3_14_draw import FULL, page, grid, words, figure


@figure("o3-14-paper-lab-court", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="An empty sheet with ten rows, numbered 1 to 10, and four empty columns with the heads year, pass or valley, "
            "kills A or B, and the answer of the losing side. A thicker line under row 6 parts the first sitting from the "
            "second one.")
def paper_lab_court(c):
    page(c, FULL, 3.6)
    n = 10
    top, high = 8.75, 0.72
    wide = (0.8, 1.5, 2.7, 2.5, 5.7)
    grid(c, 0.13, top, wide, [["No.", "year", "pass or valley?", "kills A or B?", "the answer of the losing side"], *[[str(k + 1), "", "", "", ""] for k in range(n)]], high=high, head=0.7)
    x = 0.13
    for w in (*wide, 0):
        c.segment((x, top), (x, top - 0.7 - n * high), color="muted", width=0.6)
        x += w
    c.segment((0.13, top - 0.7 - 6 * high), (0.13 + sum(wide), top - 0.7 - 6 * high), color="ink", width=2.0)
    words(c, 0.13, 0.4, "above the thick line: up to 1969; below it: the second sitting", "mutedtext", "right")
