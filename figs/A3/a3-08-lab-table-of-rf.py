"""A3, Chapter 8, fig:ppr-lab-sheet. The empty sheet for one person."""

from _a3_08 import GREY, field, lines, page, tint, words

from chb.figlib import FULL, figure

H = 3.3


@figure("a3-08-lab-table-of-rf", size=(FULL, H), kind="drawing",
        alt="An empty table with six rows, for plain 1 and 2, salt 1 and 2, sugar 1 and 2. The columns are: front in mm, lower colour in mm, its R_f, upper colour "
            "in mm, its R_f. Above it stand: name, date, paper and colour.")
def sheet(c):
    page(c, FULL, H)
    cols = (0.4, 2.7, 4.8, 6.95, 9.0, 11.15, 13.1)
    top, h = 6.55, 0.76
    words(c, 0.4, 7.9, r"name \underline{\hspace{2.2cm}}\ \ date \underline{\hspace{1.5cm}}\ \ paper \underline{\hspace{1.9cm}}\ \ colour \underline{\hspace{1.5cm}}", pos="right")
    for j, t in enumerate((("strip",), ("front", "in mm"), ("lower colour", "in mm"), (r"its $R_\mathrm{f}$",), ("upper colour", "in mm"), (r"its $R_\mathrm{f}$",))):
        lines(c, (cols[j] + cols[j + 1]) / 2, top - 0.3 - (0.2 if len(t) == 1 else 0), t, step=0.4)
    field(c, cols[0], top - 1.0, cols[-1], top, tint(GREY, 0.88))
    for r in range(6):
        y = top - 1.0 - h * r
        words(c, 1.55, y - h / 2, ("plain 1", "plain 2", "salt 1", "salt 2", "sugar 1", "sugar 2")[r])
        c.segment((cols[0], y), (cols[-1], y), color=GREY, width=1.2 if r % 2 == 0 else 0.5)
    low = top - 1.0 - 6 * h
    for x in cols:
        c.segment((x, low), (x, top), color=GREY, width=0.8)
    for y in (low, top):
        c.segment((cols[0], y), (cols[-1], y), color=GREY, width=1.2)
    words(c, 0.4, 0.45, "Turn this sheet over before the other one measures.", "mutedtext", "right")
