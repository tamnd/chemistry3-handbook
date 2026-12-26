"""B1, Chapter 5, fig:fld-breathe. A thousand molecules at two moments; each one is open with the share of a balance of -10 kJ/mol (simulated)."""

import numpy as np
from _b1 import PROTEIN, STRUT, page, tint
from _b1_05 import HOT, open_share
from chb.figlib import FULL, figure


@figure("b1-05-two-states-breathe", size=(FULL, 2.75), kind="particles",
        alt="Two squares side by side, each with a thousand small dots in rows, for two moments. Nearly all dots are teal and small, which means folded. A few are orange rings with a tail, which means open. In the second square "
            "other dots are orange than in the first.")
def draw(c):
    page(c, FULL, 2.75)
    rng = np.random.default_rng(26)
    f = open_share(-10)
    first, second = rng.random(1000) < f, rng.random(1000) < f
    assert round(1000 * f) == 17 and not (first & second).any()
    for state, x0, words in ((first, 0.45, "one moment"), (second, 7.05, "a second later")):
        for k in range(1000):
            x, y = x0 + 0.149 * (k % 40), 0.95 + 0.213 * (k // 40)
            if state[k]:
                c.path([(x - 0.1, y - 0.1), (x - 0.02, y + 0.1), (x + 0.04, y - 0.1), (x + 0.12, y + 0.09)], color="white", width=4.2)
                c.path([(x - 0.1, y - 0.1), (x - 0.02, y + 0.1), (x + 0.04, y - 0.1), (x + 0.12, y + 0.09)], color=HOT, width=2.0)
            else:
                c.circle((x, y), 0.052, n=10, fill=tint(PROTEIN, 0.35), color=None)
        c.text((x0 + 2.9, 6.45), STRUT + words)
        c.text((x0 + 2.9, 0.42), STRUT + f"{int(state.sum())} of 1000 are open", color=HOT)
