"""O1, Chapter 6, fig:mir-equal. One hundred molecules of each hand in a random mixture, and the dial that stays upright."""

import numpy as np
from _o1_06 import ONE, OTHER, dial, grey, page, tint, words

from chb.figlib import FULL, figure


def flag(c, x, y, right):
    """A molecule: a stem with a flag to its right or to its left."""
    col, m = (ONE, 1) if right else (OTHER, -1)
    c.segment((x, y - 0.13), (x, y + 0.13), color=col, width=1.3)
    c.path([(x, y + 0.13), (x + 0.15 * m, y + 0.07), (x, y + 0.01)], closed=True, fill=col, color=col, width=0.5)


@figure("o1-06-equal-parts-dark", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="A field with 200 small flags. 100 point to the right and 100 to the left, in a random order. A dial beside the field has an upright line: "
            "the light is not turned.")
def equal(c):
    page(c, FULL, 2.0)
    c.rounded_rect(0.1, 0.1, 9.3, 4.95, 0.1, fill=tint("#64748B", 0.95), color="light", width=0.8, layer=0)
    hands = np.random.default_rng(1937).permutation([True] * 100 + [False] * 100)
    assert len(hands) == 200 and hands.sum() == 100
    for k, right in enumerate(hands):
        flag(c, 0.45 + 0.447 * (k % 20), 0.4 + 0.47 * (k // 20), right)
    flag(c, 10.0, 4.55, True)
    words(c, 10.35, 4.55, r"100 turn by $+\varepsilon$", ONE, pos="right")
    flag(c, 10.0, 3.95, False)
    words(c, 10.35, 3.95, r"100 turn by $-\varepsilon$", OTHER, pos="right")
    dial(c, 11.4, 2.05, 0, r=0.8)
    words(c, 11.4, 0.8, "together: 0°")
    grey(c, 11.4, 0.3, "the film stays black")
