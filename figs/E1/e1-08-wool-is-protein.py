"""E1, Chapter 8, fig:lau-wool. The enzyme for proteins over a film of blood, a fibre of wool and a fibre of cotton."""

import math

from _e1 import page, tint
from _e1_08 import STRUT, beads, enzyme, rings

from chb.figlib import FILL, FULL, figure

PANELS = (("blood", "a protein: it is cut", "#9F1239"), ("wool", "a protein: it is cut, too", "#B45309"), ("cotton", "cellulose: nothing happens", "#6B7280"))


@figure("e1-08-wool-is-protein", size=(FULL, 2.0), kind="particles",
        alt="Three pictures with the same enzyme. Over a film of blood and over a fibre of wool, both of beads, it has a cut chain in its cleft. Over a fibre of "
            "cotton, of rings, its cleft is empty.")
def wool(c):
    page(c, FULL, 2.0)
    for k, (name, words, colour) in enumerate(PANELS):
        x0, w = 0.1 + 4.5 * k, 4.2
        c.path([(x0, 1.1), (x0 + w, 1.1), (x0 + w, 2.55), (x0, 2.55)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.88), layer=FILL)
        for row in range(3):
            y = 1.35 + 0.46 * row
            if k == 2:
                rings(c, (x0 + 0.3, y), 9, r=0.155, colour=colour)
            else:
                n = 15
                pts = [(x0 + 0.2 + 0.27 * i, y + 0.05 * math.sin(1.3 * i + row)) for i in range(n)]
                if row == 2:
                    beads(c, pts[:6], 0.11, colour)
                    beads(c, pts[9:], 0.11, colour)
                else:
                    beads(c, pts, 0.11, colour)
        q = (x0 + w / 2, 3.95)
        enzyme(c, q, 0.82, up=270)
        if k < 2:
            beads(c, [(q[0] - 0.3 + 0.3 * i, 3.22 + 0.15 * (i == 1)) for i in range(3)], 0.11, colour)
        c.text((q[0], 4.35), STRUT + "protease")
        c.text((q[0], 0.72), STRUT + name)
        c.text((q[0], 0.28), STRUT + words, color="mutedtext")
