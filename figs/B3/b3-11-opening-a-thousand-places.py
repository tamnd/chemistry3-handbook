"""B3, Chapter 11, fig:gtl-opening. The ring of DNA of a bacterium with 646 marks for GAATTC, as many as were counted in the text of one E. coli; their places on the ring are drawn by chance. Beside it the enzyme as a pair of scissors."""

import math
import random

from _b3 import DNA, note, page, tint
from _b3_01 import words
from _b3_11 import SEAM, scissors
from chb.figlib import FULL, figure


@figure("b3-11-opening-a-thousand-places", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A large pale cell. In it lies a thin blue line that closes to a long folded ring, with several hundred short red marks across it. Two pairs of scissors stand open beside it, in the same cell.")
def opening(c):
    page(c, FULL, 3.2)
    oval = [(2 * math.pi * k / 120) for k in range(120)]
    c.polygon([(6.73 + 6.55 * math.copysign(abs(math.cos(t)) ** 0.5, math.cos(t)), 4.3 + 3.65 * math.copysign(abs(math.sin(t)) ** 0.5, math.sin(t))) for t in oval], fill="#F1F5E8", color="#64748B", width=1.4)
    def at(t):
        r = 1 + 0.33 * math.cos(7 * t) + 0.10 * math.sin(3 * t)
        return 5.6 + 3.75 * r * math.cos(t), 4.3 + 2.25 * r * math.sin(t)
    n = 1400
    c.path([at(2 * math.pi * k / n) for k in range(n)], closed=True, color=DNA, width=2.0)
    r = random.Random(11)
    for _ in range(646):
        t = 2 * math.pi * r.random()
        p, q = at(t), at(t + 0.002)
        d = math.dist(p, q)
        u = (-(q[1] - p[1]) / d * 0.13, (q[0] - p[0]) / d * 0.13)
        c.segment((p[0] - u[0], p[1] - u[1]), (p[0] + u[0], p[1] + u[1]), color=SEAM, width=0.6)
    for x, y, turn in ((11.35, 5.6, 170), (11.2, 2.6, 200)):
        c.circle((x + 0.35, y + (0.02 if turn < 180 else 0.12)), 0.95, fill=tint("#0F6868", 0.8), color=None)
        scissors(c, x, y, 0.95, turn, "#0F6868")
    words(c, 5.6, 4.3, "one ring of DNA", colour=DNA)
    words(c, 0.15, 0.3, "each red mark: one GAATTC", "right", SEAM)
    note(c, 13.35, 0.3, "646 marks, drawn at places of chance")
