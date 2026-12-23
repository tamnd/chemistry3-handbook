"""B1, Chapter 1, fig:cel-check-number. Four cards with numbers of the model bacterium. The second is wrong: 3.0 million is right."""

import math

from _b1 import PROTEIN, STRUT, page
from _b1_01 import ACROSS, COUNT, NEXT_WATER, WATER_WIDTH, ball, water, wet
from _b1_numbers import PROTEIN_RESIDUES

from chb.figlib import FULL, figure

COLOURS = "real"
assert abs(COUNT["water"] / 2.3e10 - 1) < 0.03 and abs(COUNT["each"] / 7800 - 1) < 0.01
assert abs(COUNT["protein"] * PROTEIN_RESIDUES / 9.0e8 - 1) < 0.01 and COUNT["protein"] < 3.1e6
CARDS = [("23 billion", ("molecules", "of water")), ("3.0 billion", ("proteins",)), ("7800", ("molecules of water", "for each protein")),
         ("900 million", ("amino acids in", "all the proteins"))]


@figure("b1-01-check-which-number", size=(FULL, 1.7), kind="drawing",
        alt="Four cards. A molecule of water with 23 billion molecules of water. A ball with 3.0 billion proteins. A ball among dots with 7800 molecules of water for each protein. A chain of beads with 900 million amino acids in all the proteins.")
def f(c):
    page(c, FULL, 1.7)
    w, gap, low, high = 3.18, 0.24, 0.1, 4.2
    for k, (number, words) in enumerate(CARDS):
        x = 0.01 + k * (w + gap)
        m, y = x + w / 2, 3.35
        c.rounded_rect(x, low, x + w, high, 0.15, color="ink", width=0.9, fill="#FFFFFF")
        if k == 0:
            water(c, m, y + 0.1, 3.2, turn=-90)
        elif k == 1:
            ball(c, m, y, ACROSS / 2 * 0.15)
        elif k == 2:
            s = 0.15
            wet(c, m - 1.2, y - 0.62, m + 1.2, y + 0.62, NEXT_WATER * s * 1.6, [(m, y, ACROSS / 2 * s)], part=WATER_WIDTH / NEXT_WATER)
            ball(c, m, y, ACROSS / 2 * s)
        else:
            pts = [(m + 0.27 * (i - 4), y + 0.22 * math.sin(1.1 * i)) for i in range(9)]
            c.path(pts, color=PROTEIN, width=1.4)
            for p in pts:
                ball(c, *p, 0.12)
        c.text((m, 2.0), r"\large " + number)
        for i, t in enumerate(words):
            c.text((m, 1.25 - 0.45 * i), STRUT + t, color="mutedtext")
