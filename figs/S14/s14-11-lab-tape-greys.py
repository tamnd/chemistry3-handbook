"""S14, Chapter 11, fig:gia-lab-tape-greys. The greys that a sum expects when each fold halves the layers.

One layer of graphene takes 2.3 % of the light. A print of n layers on white paper is passed twice, so it gives back about
exp(-2 * 0.023 * n) of the light. The start is 300 layers.
"""

import math

from _s14_11 import MARK, STRUT, page

from chb.figlib import FULL, figure

START = 300
LAYERS = [START / 2 ** k for k in range(9)]
assert [round(n) for n in LAYERS] == [300, 150, 75, 38, 19, 9, 5, 2, 1]


def grey(n):
    """The colour on a screen for a print of n layers on white paper."""
    light = math.exp(-2 * 0.023 * n)
    v = 12.92 * light if light < 0.0031308 else 1.055 * light ** (1 / 2.4) - 0.055
    k = round(255 * max(v, 0.12))
    return f"#{k:02X}{k:02X}{k:02X}"


@figure("s14-11-lab-tape-greys", size=(FULL, 1.45), kind="drawing",
        alt="Nine square fields with the numbers 0 to 8. Fields 0 and 1 are nearly black, the next ones are dark grey, grey and pale grey, and fields 7 and 8 are almost white. "
            "Under them stands the number of layers of the sum: 300, 150, 75, 38, 19, 9, 5, 2, 1.")
def lab_tape_greys(c):
    page(c, FULL, 1.45)
    for k, n in enumerate(LAYERS):
        x = 2.35 + 1.28 * k
        c.polygon([(x - 0.5, 1.45), (x + 0.5, 1.45), (x + 0.5, 2.45), (x - 0.5, 2.45)], fill=grey(n), color="muted", width=0.6)
        c.text((x, 2.95), STRUT + str(k))
        c.text((x, 0.85), STRUT + f"{n:.0f}", color=MARK)
    c.text((0.0, 2.95), STRUT + "print", pos="right", gap=0)
    c.text((0.0, 0.85), STRUT + "layers", pos="right", color=MARK, gap=0)
