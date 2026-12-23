"""O1, Chapter 8, fig:sub-answer-three. The exchange with its two arrows, its middle and its turned product."""

import numpy as np
from _o1 import bent
from _o1_08 import CENTRE, IN, OUT, TURNED, ball, dash, page, way, words
from _o1_08_hands import centre, formula, pair

from chb.figlib import FULL, figure


@figure("o1-08-answer-three-exchanges", size=(FULL, 1.6), kind="drawing",
        alt="Left, the hydroxide ion comes to the carbon atom from the side away from bromine, with one arrow from the pair of oxygen to carbon and one from the C-Br bond to bromine. In the middle, in square "
            "brackets, oxygen and bromine are both bound with dashed lines and the three other groups stand upright. Right, OH is on the left, the three groups have folded to the right, and the bromide ion has left.")
def answer_three(c):
    page(c, FULL, 1.6)
    y = 2.15
    o, end, away = centre(c, 2.55, y, k=0.78)
    n = away + [-0.7, 0]
    words(c, *n, r"$\mathrm{HO^-}$", IN)
    pair(c, n[0] + 0.5, n[1])
    bent(c, n + [0.58, 0.05], o + [-0.17, 0.05], rise=0.16, colour=IN)
    bent(c, (o + end) / 2 + [0.05, 0.07], end + [0.3, 0.25], rise=0.35, colour=OUT)
    way(c, 4.05, y, 0.6)
    x = 6.75
    for s in (1, -1):
        c.path([(x + s * 1.55, y + 1.35), (x + s * 1.75, y + 1.35), (x + s * 1.75, y - 1.4), (x + s * 1.55, y - 1.4)], color="ink", width=0.9)
    c.text((x + 1.95, y + 1.35), r"$\ddagger$")
    m = np.array([x, y])
    c.segment(m, m + [0, 0.8], color="ink", width=1.3)
    c.polygon([m, m + [-0.42, -0.62], m + [-0.22, -0.74]], fill="ink", color=None)
    for t in np.linspace(0.3, 1, 5):
        q = m + t * np.array([0.3, -0.7])
        c.segment(q - [0.11 * t, 0.045 * t], q + [0.11 * t, 0.045 * t], color="ink", width=0.9)
    dash(c, m, m + [-0.85, 0], "ink", 1.1)
    dash(c, m, m + [0.9, 0], "ink", 1.1)
    ball(c, m, 0.13, CENTRE)
    words(c, x, y + 1.02, formula("CH_3"))
    words(c, x - 0.6, y - 0.98, formula("C_2H_5"))
    words(c, x + 0.42, y - 0.98, formula("H"))
    words(c, x - 1.14, y, formula("HO"), IN)
    words(c, x + 1.15, y, formula("Br"), OUT)
    c.text((x - 1.14, y + 0.42), r"$\delta-$", color=IN)
    c.text((x + 1.15, y + 0.42), r"$\delta-$", color=OUT)
    way(c, 8.75, y, 0.6)
    centre(c, 10.75, y, side=-1, goes="HO", colour=IN, k=0.78)
    words(c, 12.6, y, r"$+\ \mathrm{Br^-}$", OUT)
    words(c, 2.35, 0.25, "(R)")
    words(c, 10.9, 0.25, "(S), turned", TURNED)
