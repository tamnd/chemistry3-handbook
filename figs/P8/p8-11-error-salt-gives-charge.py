"""P8, Chapter 11, fig:dlv-error-charge. The wrong picture of a robbed grain, and the cloud that lies close around the charges"""

import math
import random

from _p8_11 import GRAIN, arrow, cross, grain, hook, ion, page, sign, words

from chb.figlib import figure


@figure("p8-11-error-salt-gives-charge", size=(5.3, 2.4), kind="drawing",
     alt="Two pictures. Left, with a red cross: a grain without any charges, and minus signs that swim away. Right, with a green hook: a grain with all its minus charges and plus ions in a thin layer close around it.")
def error_salt_gives_charge(c):
    page(c, 5.3, 2.4)
    grain(c, 3.4, 3.4, 1.3, GRAIN, 0.6, 1.0)
    for a in (25, 100, 165, 235, 310):
        q = math.radians(a)
        x, y = 3.4 + 1.9 * math.cos(q), 3.4 + 1.9 * math.sin(q)
        sign(c, x, y, -1, 0.2, width=1.8)
        arrow(c, (x + 0.2 * math.cos(q), y + 0.2 * math.sin(q)), (x + 0.65 * math.cos(q), y + 0.65 * math.sin(q)), "mutedtext", 1.1)
    cross(c, 0.6, 5.5, 0.22)
    grain(c, 9.9, 3.4, 1.3, GRAIN, 0.6, 1.0)
    rng = random.Random(4)
    for j in range(16):
        q = 2 * math.pi * (j + 0.5) / 16
        sign(c, 9.9 + 1.1 * math.cos(q), 3.4 + 1.1 * math.sin(q), -1, 0.15, width=1.4)
        d = 1.5 + 0.22 * rng.random()
        ion(c, 9.9 + d * math.cos(q + 0.1), 3.4 + d * math.sin(q + 0.1), 1, 0.14)
    for x, y, s in ((7.1, 4.9, 1), (7.4, 2.2, -1), (12.5, 5.0, -1), (12.7, 2.6, 1), (7.2, 3.6, -1), (12.8, 3.9, 1)):
        ion(c, x, y, s, 0.14)
    hook(c, 7.2, 5.6, 0.25)
    words(c, 3.4, 0.45, "the salt takes the charge away")
    words(c, 9.9, 0.45, "the charge stays, the cloud is close")
