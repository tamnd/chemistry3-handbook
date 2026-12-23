"""F7, Chapter 1, fig:kal-mirror-or-turn. Four pairs of flags: A and C by a turn, B and D only by a mirror."""

import math

from _f7 import page
from _f7_01 import flag

from chb.figlib import FULL, figure

PAIRS = (("A", (20, False), (110, False)), ("B", (-15, False), (60, True)), ("C", (75, True), (-40, True)), ("D", (100, False), (10, True)))


@figure("f7-01-check-mirror-or-turn", size=(FULL, 1.6), kind="drawing",
        alt="Four pairs of flags on poles, named A, B, C and D. In each pair the two poles lean in different directions. In A both flags fly to the right of the pole, in C both to the left. In B and in D one flies to the right and one to the left.")
def pairs(c):
    page(c, FULL, 1.6)
    for k, (name, one, two) in enumerate(PAIRS):
        x = 1.7 + 3.35 * k
        for (turn, left), at in ((one, (x - 0.8, 1.95)), (two, (x + 0.85, 1.95))):
            a = math.radians(turn)
            flag(c, (at[0] + 0.65 * math.sin(a), at[1] - 0.65 * math.cos(a)), turn, left, h=1.15)
        c.text((x, 0.35), name)
        if k:
            c.segment((x - 1.68, 0.3), (x - 1.68, 3.7), color="light", width=0.6)
    assert [n for n, a, b in PAIRS if a[1] != b[1]] == ["B", "D"]
