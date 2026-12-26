"""B3, Chapter 7, fig:rnp-three-bonds. The sugar of the branch A as a pentagon with its three phosphates. The corner with O is up, then 1', 2', 3', 4' clockwise."""

import math

from _b3 import page, tint
from _b3_01 import lines, words
from _b3_07 import BRANCH, INTRON, atom, bond, phosphate
from chb.figlib import FULL, figure


@figure("b3-07-three-bonds-at-one-a", size=(FULL, 3.15), aspect="auto", kind="structure",
        alt="A five-membered sugar with the base A at carbon 1 prime. A phosphate hangs at each of the carbon atoms 5 prime, 3 prime and 2 prime. The one at 5 prime goes to the letter before, the one at 3 prime to the letter behind, and the red one at 2 prime to the first letter of the intron.")
def three_bonds_at_one_a(c):
    page(c, FULL, 3.15)
    x, y, r = 6.4, 4.7, 1.05
    p = [(x + r * math.cos(math.radians(90 - 72 * k)), y + r * math.sin(math.radians(90 - 72 * k))) for k in range(5)]
    c.polygon(p, fill=tint(INTRON, 0.88), color=INTRON, width=1.8)
    atom(c, *p[0], "O")
    for k, (dx, dy) in ((1, (-0.36, -0.08)), (2, (-0.18, 0.32)), (3, (0.18, 0.32)), (4, (0.36, -0.08))):
        words(c, p[k][0] + dx, p[k][1] + dy, f"{k}\u2032", colour="mutedtext")
    bond(c, p[1], (p[1][0] + 0.75, p[1][1] + 0.45))
    c.rounded_rect(p[1][0] + 0.75, p[1][1] + 0.12, p[1][0] + 1.65, p[1][1] + 1.02, 0.12, fill="#14532D", color="#14532D", width=1.0)
    words(c, p[1][0] + 1.2, p[1][1] + 0.57, "A", colour="white")
    # 5': up to the left
    c5 = (p[4][0] - 0.75, p[4][1] + 0.55)
    bond(c, p[4], c5)
    words(c, c5[0] + 0.05, c5[1] + 0.3, "5\u2032", colour="mutedtext")
    o, q = (c5[0] - 0.75, c5[1] - 0.25), (c5[0] - 1.65, c5[1] + 0.1)
    bond(c, c5, o)
    bond(c, o, q)
    bond(c, q, (q[0] - 1.0, q[1]))
    atom(c, *o, "O")
    phosphate(c, *q)
    lines(c, q[0] - 1.1, q[1] + 0.21, ("letter", "before"), "left", "mutedtext")
    # 3': down to the left
    o, q = (p[3][0] - 0.55, p[3][1] - 0.6), (p[3][0] - 1.4, p[3][1] - 1.1)
    bond(c, p[3], o)
    bond(c, o, q)
    bond(c, q, (q[0] - 1.0, q[1]))
    atom(c, *o, "O")
    phosphate(c, *q)
    lines(c, q[0] - 1.1, q[1] + 0.21, ("letter", "behind"), "left", "mutedtext")
    # 2': down to the right
    o, q = (p[2][0] + 0.55, p[2][1] - 0.6), (p[2][0] + 1.4, p[2][1] - 1.1)
    bond(c, p[2], o, BRANCH, 2.0)
    bond(c, o, q, BRANCH, 2.0)
    bond(c, q, (q[0] + 1.0, q[1]), BRANCH, 2.0)
    atom(c, *o, "O", BRANCH)
    phosphate(c, *q)
    lines(c, q[0] + 1.1, q[1] + 0.21, ("first letter", "of the intron"), "right", BRANCH)
    words(c, x, 0.85, "at 3\u2032 and 5\u2032 the chain, at 2\u2032 the branch")
    words(c, x, 7.4, "the A inside the intron")
