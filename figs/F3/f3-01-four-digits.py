"""F3, Chapter 1, fig:val-four-digits. The four results of B. G. with their digits in columns."""

from _f3_01 import MEAN, READ, SHEET_MM, tint

from chb.figlib import WIDE, figure

ROWS = [f"{v:.4f}"[2:] for v in SHEET_MM]              # the four decimals
SAME = [len({r[k] for r in ROWS}) for k in range(4)]   # how many different digits stand in each column
assert ROWS == ["0775", "0785", "0760", "0761"] and SAME == [1, 1, 3, 3]
HEADS = ("tenths", "hundredths", "thousandths", "ten-thousandths")


@figure("f3-01-four-digits", size=(WIDE, 1.95), kind="drawing",
        alt="The numbers 0.0775, 0.0785, 0.0760 and 0.0761 under each other, each digit in a cell. In the column of the hundredths "
            "of a millimetre all four digits are 7. In the column of the thousandths stand 7, 8, 6 and 6, and in the last column "
            "5, 5, 0 and 1.")
def four_digits(c):
    w, h = 2.6, 0.82
    for i, row in enumerate(ROWS):
        y = -h * i
        c.label((-0.55, y), "0.", pos="center")
        for k, digit in enumerate(row):
            x = w * k + w / 2
            c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
                      color="muted", width=0.5, fill=tint(READ, 0.7) if SAME[k] == 1 else tint(MEAN, 0.85))
            c.label((x, y), digit, pos="center")
        c.text((4 * w + 0.2, y), "mm", pos="right", gap=0)
    for k, words in enumerate(HEADS):
        c.text((w * k + w / 2, 0.75), words, pos="center")
    c.text((w, -3 * h - 0.8), "the same each time", pos="center", color=READ)
    c.text((3 * w, -3 * h - 0.8), "not the same each time", pos="center", color=MEAN)
