"""A1, Chapter 8, fig:rdx-check-early. Two leaks in two flasks, with empty fields."""

from _a1_08 import ANALYTE, STRUT, WRONG, W, empty, page, table

from chb.figlib import FULL, figure

H = 2.1
ROWS = (("iodine goes out", "of the standard", WRONG), ("air comes in", "to the standard", ANALYTE), ("iodine goes out", "of the sample", WRONG),
        ("air comes in", "to the sample", ANALYTE))


@figure("a1-08-check-early-or-late", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with four rows: iodine goes out of the standard, air comes in to the standard, iodine goes out of the sample, air comes in to the sample. "
            "Two fields in each row are empty: whether the burette stops early or late, and whether the result is too high or too low.")
def early_or_late(c):
    page(c, FULL, H)
    mid, ys = table(c, (0.1, 3.1, 6.1, 9.7, W - 0.1), 5.2, ("leak", "in the flask", "burette: early or late?", "result: high or low?"), 4, high=1.05)
    for y, (leak, where, colour) in zip(ys, ROWS, strict=True):
        c.text((mid[0], y), STRUT + leak, color=colour)
        c.text((mid[1], y), STRUT + where)
        empty(c, mid[2], y, 1.9)
        empty(c, mid[3], y, 1.9)
