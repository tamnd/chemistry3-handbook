"""Q2, Chapter 7, fig:cnf-lab-sheet. An empty table for the nine chains of the lab."""
from _q2_07 import FULL, GREY, INK, figure, page, rect, words


@figure("q2-07-lab-table-of-angles", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="An empty table with three columns for the choice at the first bond and three rows for the choice at the second bond: a, plus and minus. Each of the nine cells has a line for the distance from ball 1 to ball 5 and a small box for a bump.")
def sheet(c):
    page(c, FULL, 2.5)
    x0, w, h, top = 2.5, 3.5, 1.45, 4.9
    words(c, x0 + 1.5 * w, 5.95, "first bond, from ball 2 to ball 3", color=GREY)
    words(c, 0.1, 5.3, "second bond,", color=GREY, pos="right", gap=0)
    words(c, 0.1, 4.88, "ball 3 to 4", color=GREY, pos="right", gap=0)
    for i, a in enumerate(("a", "+", "−")):
        words(c, x0 + (i + 0.5) * w, 5.3, a)
        words(c, 1.9, top - (i + 0.5) * h, a)
        for j in range(3):
            x, y = x0 + i * w, top - (j + 1) * h
            rect(c, x, y, x + w, y + h, color=INK, width=0.8)
            words(c, x + 0.2, y + 0.98, "1 to 5:", pos="right", gap=0, color=GREY)
            c.segment((x + 1.35, y + 0.82), (x + 2.6, y + 0.82), color=GREY, width=0.7)
            words(c, x + 2.7, y + 0.98, "cm", pos="right", gap=0, color=GREY)
            words(c, x + 0.2, y + 0.38, "too short?", pos="right", gap=0, color=GREY)
            rect(c, x + 2.0, y + 0.24, x + 2.28, y + 0.52, color=GREY, width=0.8)
