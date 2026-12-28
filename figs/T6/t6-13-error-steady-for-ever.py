"""T6, Chapter 13, section 8. The round of a place on a metal."""

import math

from _t6 import GREY, LINE, RIGHT, WRONG, mol, page, panel, says, words
from _t6_13 import COKE

from chb.figlib import FULL, MARK, figure

H = 2.45


@figure("t6-13-error-steady-for-ever", size=(FULL, H), kind="mechanism",
        alt="Two rounds of a place on a metal: a free place, a molecule A on it, and B that leaves. On the left the round goes on without an end. On the right a thin red arrow leads out of the round to a place covered by coke or sulfur, and no arrow leads back.")
def draw(c):
    page(c, FULL, H)
    for x0, title in ((0.1, "the idea"), (6.83, "the truth")):
        panel(c, x0, 0.55, x0 + 6.5, 6.1, title, colour=GREY if x0 < 1 else RIGHT)
        x, y, r = x0 + (3.25 if x0 < 1 else 2.35), 3.0, 1.5
        for k in range(3):
            a = math.pi / 2 - 2 * math.pi * k / 3
            p, q = x + r * math.cos(a), y + r * math.sin(a)
            c.path([(p - 0.33, q + 0.15), (p - 0.24, q - 0.22), (p + 0.24, q - 0.22), (p + 0.33, q + 0.15)], color=LINE, width=1.8)
            if k:
                mol(c, p, q + 0.05, "A" if k == 1 else "B", 0.2)
            arc = [a - 0.42 - (2 * math.pi / 3 - 0.84) * i / 20 for i in range(21)]
            c.path([(x + r * math.cos(t), y + r * math.sin(t)) for t in arc], color=LINE, width=1.6, arrow="->")
        words(c, x, y, ["millions of", "rounds"], colour="mutedtext")
        if x0 > 1:
            c.path([(x + 1.75, 2.3), (x + 2.75, 2.75)], color=WRONG, width=1.2, arrow="->")
            c.path([(x + 3.0, 3.05), (x + 3.09, 2.68), (x + 3.57, 2.68), (x + 3.66, 3.05)], color=LINE, width=1.8)
            c.circle((x + 3.33, 3.0), 0.27, fill=COKE, color=COKE, width=0.6, layer=MARK)
            words(c, x + 3.1, 3.75, "no way back", colour=WRONG)
            words(c, x + 2.85, 1.55, ["once in", "many millions"], colour=WRONG)
    says(c, 13.35, 0.2, "drawn as a model")
