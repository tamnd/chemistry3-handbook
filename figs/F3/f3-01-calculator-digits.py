"""F3, Chapter 1, fig:val-calculator-digits. 20.0 mm divided by 263 sheets, and the same with the two neighbouring readings."""

from _f3_01 import MEAN, READ, SHEETS, STACKS, tint

from chb.figlib import WIDE, figure

N, READING = SHEETS[2], STACKS[2][2]
ROWS = [(t, f"{t / N:.7f}") for t in (READING - 0.1, READING, READING + 0.1)]
assert (N, READING) == (263, 20.0) and [q for _, q in ROWS] == ["0.0756654", "0.0760456", "0.0764259"]


@figure("f3-01-calculator-digits", size=(WIDE, 1.5), kind="drawing",
        alt="Three rows. 19.9 mm divided by 263 is 0.0756654 mm, 20.0 divided by 263 is 0.0760456, and 20.1 divided by 263 is 0.0764259. "
            "The first digits 0.07 are the same in each row. The next two decimals differ, and the 5 in the sixth decimal is the same by chance.")
def calculator_digits(c):
    same = 0
    while len({q[same] for _, q in ROWS}) == 1:
        same += 1
    assert same == 4                                   # "0.07"
    for i, (t, q) in enumerate(ROWS):
        y = -1.35 * i
        c.text((3.4, y), f"{t:.1f} mm / {N}  =", pos="left", gap=0)
        for k, digit in enumerate(q):
            x = 4.3 + 1.0 * k
            fixed = k < same
            if digit != ".":
                c.rounded_rect(x - 0.42, y - 0.5, x + 0.42, y + 0.5, 0.08, color=READ if fixed else MEAN, width=0.7,
                               fill=tint(READ if fixed else MEAN, 0.7 if fixed else 0.88))
            c.text((x, y), digit, pos="center", color="ink" if fixed else MEAN)
        c.text((12.95, y), "mm", pos="right", gap=0)
