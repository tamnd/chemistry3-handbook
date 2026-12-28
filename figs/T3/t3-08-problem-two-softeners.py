"""T3, Chapter 8, fig:dgr-problem-two-softeners. Two molecules that make cloth soft; each has a nitrogen atom with a plus sign and two long tails."""

from _t3 import STRUT, page, words
from _t3_08 import math

from chb.figlib import FULL, figure


@figure("t3-08-problem-two-softeners", size=(FULL, 3.6), kind="structure",
        alt="Two molecules. In both a nitrogen atom with a positive charge holds two methyl groups on the left and two long arms on "
            "the right. In the upper molecule each arm is a plain zigzag of 18 carbon atoms. In the lower molecule each arm begins "
            "with two carbon atoms, then comes an oxygen atom, then a carbon atom with a second oxygen atom on a double bond, then "
            "a zigzag of 17 carbon atoms.")
def views(c):
    page(c, FULL, 3.6)
    S, R = 0.46, 0.13
    def nitrogen(y):
        n = (1.75, y)
        c.text(n, STRUT + "N$^{+}$", pos="center", gap=0)
        for s in (1, -1):
            c.segment((1.55, y + 0.2 * s), (1.2, y + 0.5 * s), width=1.4)
            c.text((1.12, y + 0.72 * s), STRUT + "H$_3$C", pos="center", gap=0)
    def zig(x, y, k, s):
        return (x + S * k, y + (R if k % 2 else -R) * s)
    for y in (6.8, 2.5):
        nitrogen(y)
    for s in (1, -1):
        a = [zig(2.5, 6.8 + 0.85 * s, k, s) for k in range(18)]
        c.segment((1.92, 6.8 + 0.22 * s), a[0], width=1.4)
        c.path(a, width=1.4)
        y = 2.5 + 0.85 * s
        b = [zig(2.5, y, k, s) for k in range(21)]
        c.segment((1.92, 2.5 + 0.22 * s), b[0], width=1.4)
        o, co = b[2], b[3]
        d = math.hypot(S, 2 * R)
        e = (0.17 * S / d, 0.17 * 2 * R * s / d)
        c.path(b[:2], width=1.4)
        c.segment(b[1], (o[0] - e[0], o[1] + e[1]), width=1.4)
        c.text(o, STRUT + "O", pos="center", gap=0)
        c.segment((o[0] + e[0], o[1] + e[1]), co, width=1.4)
        for q in (-0.045, 0.045):
            c.segment((co[0] + q, co[1]), (co[0] + q, co[1] + 0.4 * s), width=1.1)
        c.text((co[0], co[1] + 0.6 * s), STRUT + "O", pos="center", gap=0)
        c.path(b[3:], width=1.4)
        assert len(b[4:]) == 17
    words(c, 0.4, 8.65, "used first", pos="right", colour="mutedtext")
    words(c, 0.4, 4.35, "used later", pos="right", colour="mutedtext")
    c.segment((0.4, 4.85), (13.0, 4.85), color="light", width=0.8)
