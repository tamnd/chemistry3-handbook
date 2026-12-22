"""F1, Chapter 13, fig:num-prob-table. A chain in steps of one minute, with one wrong line that the reader has to find."""

from chb.figlib import WIDE, figure

WRONG = 3


def table():
    a, b, c = 1.0, 0.0, 0.0
    out = [(a, b, c)]
    for i in range(1, 5):
        go, on = 0.20 * a, 0.10 * b
        a, b, c = a - go, b + go - (0 if i == WRONG else on), c + on
        out.append((a, b, c))
    return out


ROWS = [[f"{x:.3f}" for x in row] for row in table()]
assert ROWS[2:] == [["0.640", "0.340", "0.020"], ["0.512", "0.468", "0.054"], ["0.410", "0.524", "0.101"]]


@figure("f1-13-prob-table", size=(WIDE, 1.9), kind="drawing",
        alt="A table with the time in minutes and the shares of A, B and C. At 0: 1.000, 0.000, 0.000. At 1: 0.800, 0.200, 0.000. At 2: 0.640, 0.340, 0.020. "
            "At 3: 0.512, 0.468, 0.054. At 4: 0.410, 0.524, 0.101.")
def prob_table(c):
    xs = (1.6, 5.2, 8.4, 11.6)
    for x, words in zip(xs, ("time, min", "A", "B", "C"), strict=True):
        c.text((x, 6.0), words, pos="center")
    c.path([(0, 5.45), (13.4, 5.45)], width=0.9)
    for i, row in enumerate(ROWS):
        y = 4.9 - 1.0 * i
        c.text((xs[0], y), str(i), pos="center")
        for x, w in zip(xs[1:], row, strict=True):
            c.text((x, y), w, pos="center")
        c.path([(0, y - 0.5), (13.4, y - 0.5)], width=0.3, color="muted")
    c.view(-0.1, 13.5, 0.2, 6.5)
