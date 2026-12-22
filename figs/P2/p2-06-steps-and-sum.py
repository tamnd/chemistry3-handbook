"""P2, Chapter 6, fig:fas-steps-and-sum. The steps add up to the reaction: NO3 and NO are made and used."""

from _p2_06 import MARK, N2O5

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

# The first step runs twice, because the second and the third step need one NO3 each.
BREAK = ({"N2O5": 1}, {"NO2": 1, "NO3": 1})
STEPS = (BREAK, BREAK, ({"NO2": 1, "NO3": 1}, {"NO": 1, "O2": 1, "NO2": 1}), ({"NO": 1, "NO3": 1}, {"NO2": 2}))
SUM = ({"N2O5": 2}, {"NO2": 4, "O2": 1})
for left, right in (*STEPS, SUM):
    ch.conserved(left, right)
_net = {}
for left, right in STEPS:
    for s, n in left.items():
        _net[s] = _net.get(s, 0) - n
    for s, n in right.items():
        _net[s] = _net.get(s, 0) + n
assert {s: n for s, n in _net.items() if n} == {"N2O5": -2, "NO2": 4, "O2": 1}

# Each term: its text, its column, and whether it is struck out. One NO2 of the first step is used in the second.
ROWS = (("1", (("N2O5", 0, 0),), "<=>", (("NO2", 0, 1), ("NO3", 1, 1))),
        ("1", (("N2O5", 0, 0),), "<=>", (("NO2", 0, 0), ("NO3", 1, 1))),
        ("2", (("NO2", 0, 1), ("NO3", 1, 1)), "->", (("NO2", 0, 0), ("NO", 1, 1), ("O2", 2, 0))),
        ("3", (("NO", 0, 1), ("NO3", 1, 1)), "->", (("2 NO2", 0, 0),)))
STEP, LINE, RIGHT = 2.0, 1.15, 5.4


@figure("p2-06-steps-and-sum", size=(WIDE, 2.7), kind="drawing",
        alt="Four lines with reaction steps, one under the other. Step 1 stands twice: N2O5 breaks into NO2 and NO3, "
            "and back. Step 2: NO2 and NO3 give NO2, NO and O2. Step 3: NO and NO3 give two NO2. Both NO3, the NO "
            "and one NO2 are struck out on both sides. Under a line stands the sum: 2 N2O5 give 4 NO2 and O2.")
def steps_and_sum(c):
    def term(text, x, y, gone=False):
        n, _, s = text.rpartition(" ")
        c.label((x, y), (n + r"\," if n else "") + ch.tex(s), pos="center",
                color="muted" if gone else N2O5 if s == "N2O5" else "ink")
        if gone:
            c.path([(x - 0.5, y - 0.2), (x + 0.5, y + 0.24)], color=MARK, width=0.9)

    def side(terms, x0, y):
        for i, (text, col, gone) in enumerate(terms):
            term(text, x0 + STEP * col, y, gone)
            if i:
                c.label((x0 + STEP * (col - 0.5), y), "+", pos="center")

    for i, (name, left, sign, right) in enumerate(ROWS):
        y = -LINE * i
        c.label((-1.6, y), name, pos="center", color="muted")
        side(left, 0, y)
        side(right, RIGHT, y)
        arrow(c, y, sign)
    y = -LINE * 4 - 0.25
    c.path([(-1.0, y + 0.7), (RIGHT + 2 * STEP + 0.6, y + 0.7)], width=0.7)
    side((("2 N2O5", 0, 0),), 0, y)
    side((("4 NO2", 0, 0), ("O2", 1, 0)), RIGHT, y)
    arrow(c, y, "->")


def arrow(c, y, sign):
    x0, x1 = 3.1, 4.4
    if sign == "->":
        c.arrow((x0, y), (x1, y))
        return
    for s in (1, -1):
        a, b = (x0, y + 0.07 * s), (x1, y + 0.07 * s)
        c.path([a, b], width=0.8)
        tip = b if s == 1 else a
        c.path([tip, (tip[0] - 0.2 * s, tip[1] + 0.13 * s)], width=0.8)
