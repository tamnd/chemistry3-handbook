"""P3, Chapter 13, fig:sqz-gas-of-1923. A thousand molecules in their shares."""

import random

from _p3_13 import NITRO, page, words

from chb.figlib import WIDE, figure

COLOURS = "real"
KINDS = ["H"] * 762 + ["N"] * 235 + ["A"] * 3
random.Random(1923).shuffle(KINDS)
assert len(KINDS) == 1000
INK = {"H": "#B8BEC7", "N": NITRO, "A": "#EA580C"}


@figure("p3-13-gas-of-1923", size=(WIDE, 2.7), kind="particles",
        alt="A field of a thousand small dots, 40 in a row and 25 rows. 762 are grey for hydrogen, 235 blue for nitrogen and "
            "three orange for argon. They are mixed.")
def gas_of_1923(c):
    page(c, WIDE, 2.7)
    for k, kind in enumerate(KINDS):
        x, y = 0.35 + 0.195 * (k % 40), 6.45 - 0.24 * (k // 40)
        c.circle((x, y), 0.085 if kind != "A" else 0.13, fill=INK[kind], color=None if kind != "A" else "ink", width=0.7)
    for y, kind, n, t in ((5.3, "H", "762", "hydrogen"), (3.6, "N", "235", "nitrogen"), (1.9, "A", "3", "argon")):
        c.circle((8.65, y), 0.13, fill=INK[kind], color="ink", width=0.5)
        words(c, (8.85, y), n, pos="right", size="large", gap=1)
        words(c, (8.85, y - 0.55), t, pos="right", color="mutedtext", gap=1)
