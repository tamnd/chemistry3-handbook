"""M1, Chapter 13, fig:hrd-cool-the-chain. Rubber at five temperatures: how far a piece of a chain gets."""

import math

from _m1_13 import COLD, HOT, minus, page, panel, plate, tangle, words

from chb.figlib import FULL, figure


STEPS = [(25, 0.55, "soft"), (0, 0.45, "soft"), (-25, 0.34, "crystals in hours"), (-60, 0.2, "slow"), (-72, 0.0, "stopped")]


@figure("m1-13-cool-the-chain", size=(FULL, 2.2), kind="particles",
        alt="Five panels with bent chains, for 25, 0, minus 25, minus 60 and minus 72 degrees Celsius. The arrows on the chains get shorter from left to right and are gone in the last one. The panel "
            "at minus 25 degrees has a folded crystal among the chains.")
def cool(c):
    page(c, FULL, 2.2)
    for k, (t, r, say) in enumerate(STEPS):
        x = 0.1 + 2.7 * k
        panel(c, x, 1.0, x + 2.55, 4.6, colour=HOT if t > 0 else COLD, k=0.96)
        words(c, x + 1.27, 5.0, f"{minus(t)} °C")
        words(c, x + 1.27, 0.55, say, "mutedtext")
        if t == -25:
            plate(c, x + 0.75, 2.2, 1.1, 0.18, 7)
            tangle(c, (x + 0.15, 1.15, x + 2.4, 2.05), 3, 34, seed=4)
            tangle(c, (x + 0.15, 3.45, x + 2.4, 4.45), 3, 34, seed=5)
        else:
            tangle(c, (x + 0.15, 1.15, x + 2.4, 4.45), 7, 40, seed=6)
        for a, b, w in ((0.6, 1.6, 40), (1.8, 1.8, 120), (0.7, 3.9, -30), (1.9, 3.8, 215)):
            if r:
                c.arrow((x + a, b), (x + a + r * math.cos(math.radians(w)), b + r * math.sin(math.radians(w))), color=HOT, width=1.5)
