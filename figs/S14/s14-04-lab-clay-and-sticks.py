"""S14, Chapter 4, fig:shr-lab-clay-and-sticks. The four kinds of clay balls with their marks, and the first model."""

import math

import numpy as np
from _s14_04 import page, words
from _s14_04_clay import MARKS, SIZE, ball, hole, stick
from chb.figlib import FULL, figure

COLOURS = "real"
K = 0.62                                           # cm in the drawing for 1 cm of the lab
PLACES = {1: [270], 2: [215, 325], 3: [210, 270, 330], 4: [45, 135, 225, 315]}


@figure("s14-04-lab-clay-and-sticks", size=(FULL, 1.75), kind="apparatus",
        alt="Four clay balls with their marks: a small white one for hydrogen with one mark, a red one for oxygen with two, a blue one for "
            "nitrogen with three and a dark one for carbon with four. Beside them a toothpick, and a model: an oxygen ball with two "
            "toothpicks to two hydrogen balls.")
def clay(c):
    page(c, FULL, 1.75)
    for i, (s, n) in enumerate(MARKS.items()):
        x, y = 0.95 + 1.75 * i, 3.1
        ball(c, (x, y), s, K)
        for t in PLACES[n]:
            a, r = math.radians(t), 0.72 * K * SIZE[s]
            hole(c, (x + r * math.cos(a), y + r * math.sin(a)), K)
        words(c, (x, 2.15), f"{n} mark" + ("s" if n > 1 else ""), size="footnotesize")
    p, q = np.array([1.6, 1.15]), np.array([1.6 + 6.5 * K, 1.15])
    stick(c, p, q, K)
    words(c, ((p[0] + q[0]) / 2, 0.6), "one toothpick is one shared pair", size="footnotesize")
    o, arm = np.array([10.6, 2.75]), 3.6 * K
    for t in (215, 325):
        h = o + arm * np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        stick(c, o, h, K)
        ball(c, h, "H", K)
    ball(c, o, "O", K)
    words(c, (10.6, 0.6), r"first model: $\mathrm{H_2O}$", size="footnotesize")
