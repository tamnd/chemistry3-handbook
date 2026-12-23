"""A1, Chapter 8, fig:rdx-who-else. What gives electrons to iodine in a sample, and what gives none."""

from _a1_08 import ANALYTE, MATRIX, STRUT, WRONG, W, cross, hook, page, row, table

from chb.figlib import FULL, figure

H = 2.55
ROWS = (("vitamin C", 2, "1 vitamin C", ANALYTE), ("sulfite", 2, "1 vitamin C", WRONG), ("citric acid", 0, "nothing", MATRIX), ("sugar", 0, "nothing", MATRIX),
        ("starch", 0, "nothing", MATRIX))


@figure("a1-08-who-else-answers", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with five rows. Vitamin C gives two electrons to iodine and counts as one vitamin C. Sulfite gives two electrons as well and counts as one vitamin C. "
            "Citric acid, sugar and starch give none and count as nothing.")
def who(c):
    page(c, FULL, H)
    mid, ys = table(c, (0.1, 3.7, 6.3, 9.6, W - 0.1), 6.35, ("in the sample", "takes iodine?", "electrons it gives", "it is counted as"), 5, high=1.1)
    for y, (name, n, count, colour) in zip(ys, ROWS, strict=True):
        c.text((mid[0], y), STRUT + name, color=colour)
        (hook if n else cross)(c, mid[1], y)
        if n:
            row(c, mid[2], y, n, r=0.14, step=0.36)
        else:
            c.text((mid[2], y), STRUT + "none", color="mutedtext")
        c.text((mid[3], y), STRUT + count, color=WRONG if name == "sulfite" else "ink" if n else "mutedtext")
