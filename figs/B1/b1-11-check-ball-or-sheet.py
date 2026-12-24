"""B1, Chapter 11, fig:lip-ball-or-sheet. Four molecules as signs with the area of the head. A disc has the area of its head on one scale."""

import math

from _b1 import page
from _b1_11 import lipid, panel, say, tag
from chb.figlib import FULL, figure

H = 1.95


@figure("b1-11-check-ball-or-sheet", size=(FULL, H), kind="drawing",
        alt="Four signs in boxes. A: one tail, head 0.65 square nanometres. B: one tail, head 0.45. C: two tails, head 0.65. D: two tails, head 0.38.")
def f(c):
    page(c, FULL, H)
    for k, (letter, tails, area) in enumerate((("A", 1, 0.65), ("B", 1, 0.45), ("C", 2, 0.65), ("D", 2, 0.38))):
        x = 0.1 + 3.34 * k
        panel(c, x, 0.1, x + 3.2, 4.85)
        tag(c, letter, x + 0.3, 4.52)
        r = math.sqrt(area / math.pi)
        lipid(c, (x + 1.6, 4.0 - 0.1), -90, tails, 2.5, r, gap=0.3, seed=(4, 5, 11, 7)[k], soft=0.06, width=2.0)
        say(c, x + 1.6, 0.6, f"{area:.2f} nm²")
