"""O2, Chapter 1, fig:mov-problem-ring. Cyclobutanone with the measured angle at the carbon atom of C=O."""

import math

from _o2 import page
from _o2_01 import ink, say

from chb.figlib import FULL, figure

H = 1.65
HALF = math.radians(93.1 / 2)
CO, CC = 1.202, 1.53                      # angstroms, for the drawing


@figure("o2-01-problem-ring-of-four", size=(FULL, H), aspect="auto", kind="structure",
        alt="A ring of four carbon atoms with C=O at its left corner. The angle inside the ring at the carbon atom of C=O is 93.1 degrees.")
def ring(c):
    page(c, FULL, H)
    x, y, s = 5.8, 2.1, 1.05
    up, low = (x + s * CC * math.cos(HALF), y + s * CC * math.sin(HALF)), (x + s * CC * math.cos(HALF), y - s * CC * math.sin(HALF))
    far = (2 * s * CC * math.cos(HALF) + x - 0.1, y)
    for p, q in (((x, y), up), (up, far), (far, low), (low, (x, y))):
        c.segment(p, q, color="ink", width=1.3)
    for d in (-0.055, 0.055):
        c.segment((x, y + d), (x - s * CO + 0.22, y + d), color="ink", width=1.1)
    c.label((x - s * CO, y), "\\mathrm{O}", pos="center", color=ink("O"))
    r = 0.5
    c.path([(x + r * math.cos(t), y + r * math.sin(t)) for t in [HALF * (k / 12 - 1) for k in range(25)]], color="#0F6868", width=1.0)
    say(c, x + 0.62, y, "93.1°", "#0F6868", "right")
