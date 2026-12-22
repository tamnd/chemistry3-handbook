"""F1, Chapter 12, fig:apx-digit-sheet. The sheet of the paper lab, with two rows filled in by a calculator of ten digits."""

from decimal import Decimal, localcontext

from _f1_12 import SHORT

from chb.figlib import FULL, figure


def row(n):
    with localcontext() as ctx:
        ctx.prec = 10
        x = Decimal(1) / 3 / Decimal(10) ** n
        return (x.exp() - 1) / x, 1 + x / 2 + x * x / 6


SHOWN = [tuple(f"{v:.9f}" for v in row(n)) for n in (0, 1)]
assert SHOWN == [("1.186837275", "1.185185186"), ("1.016853420", "1.016851852")]
AGREE = [next(k for k, (a, b) in enumerate(zip(*r)) if a != b) for r in SHOWN]
assert AGREE == [4, 7]
STEP, COLS = 0.42, (0, 1.9, 6.4, 12.6, 18.8, 22.0)
HEADS = ("$n$", "$x$", r"$(\mathrm{e}^x - 1)/x$", "$1 + x/2 + x^2/6$", "agree")


@figure("f1-12-digit-sheet", size=(0.95 * FULL, 2.7), kind="drawing",
        alt="A table with the columns n, x, the formula, the series, and the number of digits that agree. The rows 0 and 1 are filled in: 1.186837275 beside "
            "1.185185186 with 3 digits equal, and 1.016853420 beside 1.016851852 with 6 equal. The rows 2 to 5 are empty, and dots show that it goes on to 17.")
def digit_sheet(c):
    top, high = 9.6, 1.25
    for k in range(8):
        c.segment((0, top - k * high), (COLS[-1], top - k * high), color="#5C656D", width=1.2 if k in (0, 1) else 0.6)
    for x in COLS:
        c.segment((x, top), (x, top - 7 * high), color="#5C656D", width=0.8)
    for k, h in enumerate(HEADS):
        x = (COLS[k] + COLS[k + 1]) / 2
        if h.startswith("$"):
            c.label((x, top - 0.62), h.strip("$"), pos="center")
        else:
            c.text((x, top - 0.62), h, pos="center")
    for n in range(6):
        y = top - (n + 1.62) * high
        c.label(((COLS[0] + COLS[1]) / 2, y), str(n), pos="center")
        if n < 2:
            c.label(((COLS[1] + COLS[2]) / 2, y), ("1/3", "1/30")[n], pos="center")
            for col, digits in zip((2, 3), SHOWN[n]):
                x0 = COLS[col] + 0.95
                for k, ch in enumerate(digits):
                    c.label((x0 + k * STEP, y - 0.17 if ch == "." else y), ch, pos="center")
                cut = x0 + (AGREE[n] - 0.5) * STEP
                c.segment((cut, y - 0.5), (cut, y + 0.5), color=SHORT, width=1.8)
            c.label(((COLS[4] + COLS[5]) / 2, y), str(AGREE[n] - 1), pos="center", color=SHORT)
    c.text((COLS[-1] / 2, top - 7 * high - 0.6), "and so on, to n = 17", pos="center")
