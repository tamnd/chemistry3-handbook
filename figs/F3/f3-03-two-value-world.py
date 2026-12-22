"""F3, Chapter 3, fig:sca-two-value-world. The four samples of two from a world with the values 0 and 1."""

from itertools import product

from _f3_03 import MEAN, READ, SPREAD, tint

from chb.figlib import FULL, figure

ROWS = [(a, b, (a + b) / 2, (a - b) ** 2 / 2) for a, b in product((0, 1), repeat=2)]
SQ = [r[3] for r in ROWS]
assert SQ == [0, 0.5, 0.5, 0] and sum(SQ) / 4 / 2 == 1 / 8 and sum(SQ) / 4 / 1 == 1 / 4
WORDS = {0: "0", 0.5: r"\tfrac{1}{2}", 0.25: r"\tfrac{1}{4}", 0.125: r"\tfrac{1}{8}", 1: "1"}


@figure("f3-03-two-value-world", size=(FULL, 2.6), kind="drawing",
        alt="A table with a row for each of the four samples of two: 0 and 0, 0 and 1, 1 and 0, 1 and 1. The sums of the "
            "squares are 0, one half, one half and 0. Divided by N, which is 2, they are 0, one quarter, one quarter, 0, "
            "with the average one eighth. Divided by N minus 1, which is 1, the average is one quarter, the right value.")
def two_value_world(c):
    cols = (1.0, 3.7, 6.1, 8.5, 11.0)
    for x, words in zip(cols, ("sample", "its mean", "sum of squares", "divided by 2", "divided by 1"), strict=True):
        c.text((x, 4.15), words)
    c.segment((-0.2, 3.8), (12.1, 3.8), color="muted", width=0.5)
    for i, (a, b, m, q) in enumerate(ROWS):
        y = 3.35 - 0.72 * i
        for x, v in ((0.65, a), (1.35, b)):
            c.circle((x, y), 0.27, color=READ, width=0.9, fill=tint(READ, 0.5) if v else "white")
            c.label((x, y), str(v), pos="center")
        for x, v, colour in ((cols[1], m, MEAN), (cols[2], q, "ink"), (cols[3], q / 2, "ink"), (cols[4], q, "ink")):
            c.label((x, y), WORDS[v], pos="center", color=colour)
    c.segment((-0.2, 0.78), (12.1, 0.78), color="muted", width=0.5)
    c.text((4.9, 0.35), "average over the four samples")
    c.label((cols[3], 0.35), WORDS[0.125], pos="center")
    c.label((cols[4], 0.35), WORDS[0.25], pos="center", color=SPREAD)
    c.text((cols[3], -0.2), "too small")
    c.text((cols[4], -0.2), "right", color=SPREAD)
