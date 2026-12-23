"""A1, Chapter 8, fig:rdx-check-factor. Three rows with the numbers of electrons and an empty field for the factor."""

from _a1_08 import ANALYTE, STRUT, TITRANT, W, empty, page, table

from chb.figlib import FULL, figure

H = 1.75
ROWS = (("dichromate", "takes 6", "iodine", "thiosulfate", "gives 1"), ("oxygen", "takes 4", "manganese, iodine", "thiosulfate", "gives 1"),
        ("vitamin C", "gives 2", "nobody", "iodine", "takes 2"))


@figure("a1-08-check-which-factor", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three rows. Dichromate takes 6, iodine is in the middle, thiosulfate gives 1. Oxygen takes 4, manganese and iodine are in the middle, "
            "thiosulfate gives 1. Vitamin C gives 2, nobody is in the middle, iodine takes 2. The field for the factor is empty in each row.")
def which(c):
    page(c, FULL, H)
    mid, ys = table(c, (0.1, 2.5, 4.1, 7.3, 9.6, 11.2, W - 0.1), 4.3, ("first", "electrons", "in the middle", "last", "electrons", "factor"), 3, high=1.1)
    for y, cells in zip(ys, ROWS, strict=True):
        for x, t, colour in zip(mid, cells, (ANALYTE, "ink", "mutedtext", TITRANT, "ink"), strict=False):
            c.text((x, y), STRUT + t, color=colour)
        empty(c, mid[5], y)
