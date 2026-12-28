"""P10, Chapter 7, section 1. A closed hourglass and two with a hole."""

import random

from _p10_07 import INK, SAND, hourglass, page, says, soft, words

from chb.figlib import FULL, MARK, figure

H = 3.3


@figure("p10-07-closed-or-open", size=(FULL, H), kind="drawing",
        alt="Three hourglasses with mothers in the upper glass and daughters in the lower one. The first is closed. The second has a hole in the lower glass, and sand lies on the table beside it, so too few daughters are left. The third has a hole in the upper glass, sand has run out there, and too few mothers are left.")
def draw(c):
    page(c, FULL, H)
    r = random.Random(4)
    c.segment((0.2, 1.75), (13.3, 1.75), color=INK, width=1.0)
    for x, up, down in ((2.3, 0.62, 0.42), (6.75, 0.62, 0.2), (11.2, 0.36, 0.42)):
        hourglass(c, x, 4.35, 1.15, 2.48, up, down)
    for px, py, tox in ((7.72, 2.3, 8.35), (11.56, 5.0, 12.85)):
        c.path(soft([(px, py), (px + 0.55 * (tox - px), py + 0.05), (tox - 0.03, py - 0.35), (tox, 1.95)]), color=SAND, width=2.0)
        c.circle((px, py), 0.09, fill="#ffffff", color=INK, width=1.2, layer=MARK)
        for _ in range(26):
            a = r.gauss(0, 0.17)
            c.circle((tox + a, 1.82 + max(0.0, 0.24 - abs(a)) * r.random()), 0.035, fill=SAND, color=SAND, width=0.2, layer=MARK)
    words(c, 1.0, 5.1, "mothers", colour="mutedtext")
    words(c, 1.0, 3.75, "daughters", colour="mutedtext")
    for x, what in ((2.3, ["closed:", "the time is right"]), (6.75, ["a hole below: too few", "daughters, seems too young"]), (11.2, ["a hole above: too few", "mothers, seems too old"])):
        words(c, x, 1.05, what)
    says(c, 13.35, 0.2, "drawn")
