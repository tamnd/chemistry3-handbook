"""F2, Chapter 10, fig:mel-two-bottles. Two bottles without a label, the same white crystals, and the same melting point."""

import random

from _f2_10 import crystal, tint
from _f2_label import GLASS, bottle, card

from chb.figlib import FULL, figure


@figure("f2-10-two-bottles-no-label", size=(FULL, 2.5), kind="drawing",
        alt="Two equal glass bottles. Both are half full of white crystals, and on both the label is empty except for a question mark. Beside each of them stands a card with "
            "the words melts at 133 degrees Celsius.")
def two_bottles(c):
    c.view(-7.6, 7.6, -0.4, 5.6)
    for s, seed in ((-1, 3), (1, 8)):
        x = 2.05 * s
        bottle(c, x, 0, 2.7, 4.3, colour=GLASS, k=0.82)
        rnd = random.Random(seed)
        for i in range(11):
            for k in range(7):
                crystal(c, x - 1.12 + 2.24 * (i + 0.5) / 11 + rnd.uniform(-0.05, 0.05), 0.2 + 0.23 * k + rnd.uniform(-0.04, 0.04), 0.125, rnd)
        card(c, x - 0.95, 1.95, x + 0.95, 3.0, width=0.7, r=0.06)
        c.text((x, 2.48), "?", size="Large", gap=0)
        card(c, x + s * 3.55 - 1.65, 0.9, x + s * 3.55 + 1.65, 2.5, fill=tint(GLASS, 0.9), width=0.7)
        c.text((x + s * 3.55, 2.05), "melts at", gap=0, size="small")
        c.text((x + s * 3.55, 1.4), "133 °C", gap=0)
