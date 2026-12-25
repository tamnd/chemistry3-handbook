"""S15, Chapter 1, fig:gra-check-power. Two rows of cards to put in order."""

from _s15 import MARK, page

from chb.figlib import WIDE, figure, tint

ROWS = (((4, 3), (9, 2), (2, 5)), ((3, -3), (8, -5), (1, -1)))
assert [sorted(row, key=lambda t: t[0] * 10.0 ** t[1]) for row in ROWS] == [[(9, 2), (4, 3), (2, 5)], [(8, -5), (3, -3), (1, -1)]]


@figure("s15-01-check-power", size=(WIDE, 1.5), kind="drawing",
        alt="Two rows with three cards each. First row: 4 times 10 to the 3, 9 times 10 to the 2, 2 times 10 to the 5. Second row: 3 times 10 to the minus 3, 8 times 10 to the minus 5, 1 times 10 to the minus 1.")
def cards(c):
    page(c, WIDE, 1.5)
    for j, row in enumerate(ROWS):
        y = 2.85 - 1.75 * j
        c.text((0.55, y), "ab"[j], color=MARK, size="large")
        for k, (n, e) in enumerate(row):
            x = 2.7 + 3.2 * k
            c.rounded_rect(x - 1.35, y - 0.62, x + 1.35, y + 0.62, 0.15, width=1.0, color=MARK, fill=tint(MARK, 0.92))
            c.label((x, y), rf"{n} \times 10^{{{e}}}", pos="center", size="large")
