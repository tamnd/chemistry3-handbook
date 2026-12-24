"""F7, Chapter 6, fig:chr-card. A card with four fields, its moves and five patterns."""

import numpy as np
from _f7 import MIRROR, TURN, mark, page
from _f7_06 import ROWS, square, tint

from chb.figlib import FULL, figure

# upper left, upper right, lower left, lower right
PATTERNS = {"A": (1, 1, 1, 1), "B": (1, -1, 1, -1), "C": (1, 1, -1, -1), "D": (1, -1, -1, 1), "F": (1, 0, 0, 0)}


@figure("f7-06-problem-table-of-a-card", size=(FULL, 2.6), kind="drawing",
        alt="Above a card with four fields, the sign of a half turn in its middle, an upright broken line m1 and a flat broken line m2. Under it five small cards. A has plus in all fields. B has plus in the two left fields and minus in the two right ones. C has plus in the upper fields and minus in the lower ones. D has plus at the upper left and lower right, minus in the two others. F has a single plus at the upper left.")
def card(c):
    page(c, FULL, 2.6)
    x, y, w, h = 6.75, 4.6, 1.35, 0.85
    square(c, (x - w, y - h), (x + w, y + h), color="ink", fill="white", width=1.4)
    c.segment((x, y - h - 0.4), (x, y + h + 0.4), color=MIRROR, width=1.4, dash="dashed")
    c.segment((x - w - 0.4, y), (x + w + 0.4, y), color=MIRROR, width=1.4, dash="dashed")
    mark(c, (x, y), 2, r=0.22)
    c.label((x + 0.45, y + h + 0.35), "m_1", pos="center", color=MIRROR)
    c.label((x + w + 0.75, y), "m_2", pos="center", color=MIRROR)
    c.label((x + 0.5, y + 0.4), "C_2", pos="center", color=TURN)
    assert np.allclose(np.mean([PATTERNS[n] for n in "ABCD"], axis=0), PATTERNS["F"])
    moves = ((0, 1, 2, 3), (3, 2, 1, 0), (1, 0, 3, 2), (2, 3, 0, 1))
    found = {n: tuple(PATTERNS[n][m[0]] for m in moves) for n in "ABCD"}
    assert sorted(found.values()) == sorted(ROWS["C2v"].values())
    w, h = 0.95, 0.6
    for k, (name, marks) in enumerate(PATTERNS.items()):
        at = (1.4 + 2.68 * k, 1.75)
        for j, v in enumerate(marks):
            p = (at[0] + w * (j % 2 - 1), at[1] - h * (j // 2))
            square(c, p, (p[0] + w, p[1] + h), color="muted", fill=tint(TURN, 0.72) if v > 0 else "white", width=0.7)
            c.label((p[0] + w / 2, p[1] + h / 2), "+" if v > 0 else "-" if v < 0 else "0", pos="center", color=TURN if v > 0 else MIRROR if v < 0 else "mutedtext")
        square(c, (at[0] - w, at[1] - h), (at[0] + w, at[1] + h), color="ink", fill=None, width=1.2)
        c.text((at[0], 0.65), name)
