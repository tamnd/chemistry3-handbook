"""O2, Chapter 12, fig:amn-no-hand. Two mirror images of an amine in two valleys, with a low pass between them."""

import numpy as np
from _o2_12 import CENTRE, IN, OUT, RICH, TRAFFIC, WRONG, lines, page, pyramid, span, words

from chb.figlib import FULL, figure

H = 2.75
LOW, HIGH = 1.1, 3.0
THREE = (IN, OUT, RICH)


@figure("o2-12-hand-that-does-not-last", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve of energy with two valleys of the same depth and a low hill of 29 kJ/mol between them. In each valley stands a pyramid with three groups in three colours, on the left with the "
            "nitrogen atom above and on the right below. A dashed wall for a carbon atom goes up out of the picture.")
def hand(c):
    page(c, FULL, H)
    x = np.linspace(1.6, 11.86, 200)
    u = (x - 6.73) / 2.9
    y = LOW + (HIGH - LOW) * (1 - u * u) ** 2
    keep = y < 5.6
    wall = LOW + 14 * (1 - u * u) ** 2
    w = (np.abs(u) < 1) & (wall < 6.7)
    for side in (u < 0, u > 0):
        c.path(np.stack([x[w & side], wall[w & side]], axis=1), color=TRAFFIC, width=1.3, dash="dashed")
    c.path(np.stack([x[keep], y[keep]], axis=1), color=CENTRE, width=2.0)
    c.path([(3.83, LOW), (6.73, LOW)], color="muted", width=0.8, dash="dotted")
    span(c, 6.73, LOW + 0.03, HIGH - 0.04, WRONG)
    words(c, 6.95, 1.75, r"29 kJ/mol", WRONG, pos="right")
    pyramid(c, 3.83, 2.35, 0.95, 1, THREE)
    pyramid(c, 9.63, 2.95, 0.95, -1, THREE)
    words(c, 3.83, 0.5, "one hand")
    words(c, 9.63, 0.5, "the other hand")
    lines(c, 6.73, 4.6, ("nitrogen:", "over the pass"), CENTRE)
    lines(c, 6.73, 6.2, ("carbon with four", "groups: no pass"), TRAFFIC)
