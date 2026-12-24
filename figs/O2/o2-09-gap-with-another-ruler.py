"""O2, Chapter 9, fig:bnz-ruler. One measured heat beside three imagined molecules. The moving figure has the same name."""

import math

from _o2_09 import HEAT, OUT, TRIENE, WRONG, bar, bond, page, span, sticks, words

from chb.figlib import FULL, figure

H = 3.4
FLOOR, UNIT = 0.9, 5.3 / 355.8


def chain(c, x, y, n=0.52):
    """(E)-hexa-1,3,5-triene as a zigzag with its middle at (x, y)."""
    a = n * math.cos(math.radians(30))
    p = [(x + (k - 2.5) * a, y + (0.25 if k % 2 else -0.25) * n) for k in range(6)]
    for k in range(5):
        bond(c, p[k], p[k + 1], 1 if k % 2 else 2)


@figure("o2-09-gap-with-another-ruler", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three pairs of bars. In each pair the filled bar is benzene, 205.3 kJ/mol. The outline beside it is the imagined molecule: 355.8 with cyclohexene as the ruler, 344.4 with "
            "cyclohexa-1,3-diene and 332.3 with hexa-1,3,5-triene. The gaps are 150.5, 139.1 and 127.0 kJ/mol.")
def rulers(c):
    page(c, FULL, H)
    y = lambda v: FLOOR + UNIT * v  # noqa: E731
    b = HEAT["benzene"][0]
    c.path([(0.2, FLOOR), (13.25, FLOOR)], color="ink", width=1.6)
    rows = ((2.3, "cyclohexene, three times", 3 * HEAT["cyclohexene"][0]), (6.75, "the diene, 1.5 times", 1.5 * HEAT["cyclohexa-1,3-diene"][0]), (11.2, "the open triene, once", TRIENE))
    for x, name, v in rows:
        bar(c, x - 0.75, FLOOR, y(b), 1.2)
        words(c, x - 0.75, y(b) - 0.4, f"${b}$", OUT)
        bar(c, x + 0.75, FLOOR, y(v), 1.2, WRONG, None, 1.3, "dashed")
        words(c, x + 0.75, y(v) + 0.32, f"${v:.1f}$", WRONG)
        span(c, x - 0.35, y(b), y(v))
        words(c, x - 0.5, (y(b) + y(v)) / 2, f"${v - b:.1f}$", WRONG, "left")
        c.path([(x - 0.6, y(v)), (x + 0.15, y(v))], color=WRONG, width=0.7, dash="dotted")
        words(c, x, FLOOR - 0.4, name)
        words(c, x - 0.75, FLOOR + 0.4, "benzene", OUT)
    chain(c, 11.2, y(332.3) + 1.05)
    sticks(c, 2.3, y(355.8) + 1.2, 6, (1,), bondlength=0.55)
    sticks(c, 6.75, y(344.4) + 1.2, 6, (1, 3), bondlength=0.55)
