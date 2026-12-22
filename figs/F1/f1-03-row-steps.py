"""F1, Chapter 3, fig:bal-row-steps. The table of the propane flame on its way to the answer, in five steps with fractions."""

from fractions import Fraction as F

from _f1_03 import GREEN, PROPANE, RED, grid, reduced

from chb.figlib import FULL, figure

T = [PROPANE]


def add(m, i, k, j):
    """Row i plus k times row j."""
    return [[a + k * b for a, b in zip(r, m[j], strict=True)] if n == i else list(r) for n, r in enumerate(m)]


def times(m, i, k):
    return [[k * a for a in r] if n == i else list(r) for n, r in enumerate(m)]


T.append(times(T[-1], 0, F(1, 3)))
T.append(add(T[-1], 1, -8, 0))
T.append([T[-1][0], T[-1][2], T[-1][1]])
T.append(times(times(T[-1], 1, F(1, 2)), 2, F(-3, 8)))
T.append(add(add(T[-1], 0, F(-1, 3), 2), 1, -1, 2))
assert T[-1] == reduced(PROPANE)[0] == [[1, 0, 0, F(1, 4)], [0, 1, 0, F(5, 4)], [0, 0, 1, F(-3, 4)]]
assert T[2][1] == [0, 0, F(-8, 3), 2]
WORDS = ("the start", "row 1 divided by 3", "row 2 minus 8 times row 1", "rows 2 and 3 change places", "rows 2 and 3 divided",
         "clean the third column")
MARKS = ((), (0,), (1,), (1, 2), (1, 2), (0, 1))


@figure("f1-03-row-steps", size=(FULL, 3.0), kind="drawing",
        alt="Six tables of three rows and four columns. The start is 3 0 1 0, 8 0 0 2, 0 2 2 1. The end is 1 0 0 1/4, 0 1 0 5/4, 0 0 1 -3/4: each of the "
            "first three columns has a single 1. The rows that a step changes are marked.")
def row_steps(c):
    for k, m in enumerate(T):
        x, y = 0.9 + 7.0 * (k % 3), 6.6 - 5.0 * (k // 3)
        grid(c, (x, y), m, dx=1.0, dy=0.98, shade={(i, j): RED for i in MARKS[k] for j in range(4)} if k < 5 else
             {(i, j): (GREEN if j == 3 else RED) for i in range(3) for j in range(4) if j == 3 or i in (0, 1)})
        c.text((x + 1.5, y + 1.25), f"({'abcdef'[k]}) {WORDS[k]}", pos="center")
        if k % 3 < 2:
            c.arrow((x + 3.95, y - 0.98), (x + 5.05, y - 0.98), width=1.0)
    c.view(0, 19.9, -1.1, 8.3)
