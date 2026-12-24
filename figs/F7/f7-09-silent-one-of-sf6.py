"""F7, Chapter 9, fig:see-silent. The silent vibration of sulfur hexafluoride."""

import numpy as np
from _f7 import page, row
from _f7_08 import CLASS, ROWS, SIXFOLD, ball_and_stick
from _f7_09 import lights

from chb.figlib import FULL, figure

STICKS = [(0, k) for k in range(1, 7)]
SILENT = np.array([[1.0 if abs(p[0]) > 1 else -1.0 if abs(p[1]) > 1 else 0.0] for p in SIXFOLD]) * np.array([[0, 0, 1.0]])


def row_of(pattern):
    """The mean of the pattern over all moves with the characters of T2u gives the pattern back, if it belongs to this row."""
    p = np.array(SIXFOLD, float)
    total = np.zeros_like(p)
    order = sum(len(k) for k in CLASS["Oh"])
    for k, value in zip(CLASS["Oh"], ROWS["Oh"]["T2u"], strict=True):
        for m in k:
            m = np.asarray(m, float)
            moved = (m @ p.T).T
            to = [int(np.argmin(np.linalg.norm(p - q, axis=1))) for q in moved]
            new = np.zeros_like(p)
            new[to] = (m @ pattern.T).T
            total += value * new
    return total * 3 / order


@figure("f7-09-silent-one-of-sf6", size=(FULL, 2.7), kind="drawing",
        alt="Sulfur hexafluoride twice: at rest, and with arrows. Two fluorine atoms that stand opposite each other move up, and the two beside them move down. The sulfur atom and the fluorine atoms above and below stay at rest. Two up and two down give a sum of zero.")
def silent(c):
    page(c, FULL, 2.7)
    assert np.allclose(row_of(SILENT), SILENT) and np.allclose(SILENT.sum(axis=0), 0)
    a, b = lights("Oh")
    assert "T2u" not in a + b
    symbols = ["S"] + ["F"] * 6
    for x, u in ((3.0, None), (8.3, SILENT)):
        ball_and_stick(c, (24, 16, 1.0, (x, 3.6)), symbols, SIXFOLD, STICKS, u, 0.85, size=1.2, width=2.2)
    c.text((3.0, 0.75), "at rest", size="small", color="mutedtext")
    c.text((8.3, 0.75), "two up, two down", size="small", color="mutedtext")
    c.label((11.9, 4.6), row("T2u"), pos="center")
    c.text((11.9, 3.8), "no infrared", size="small")
    c.text((11.9, 3.3), "no Raman", size="small")
    c.text((11.9, 2.6), "sum: 0", size="small")
