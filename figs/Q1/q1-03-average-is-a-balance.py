"""Q1, Chapter 3, fig:ope-average-is-a-balance. A lopsided cloud on a bar: level at its average, tilted when the support stands elsewhere."""

import math

from _q1_03 import FILL, GREY, INK, RIGHT, SQUARE, W90, WRONG, np, page, sign, text, tint

from chb.figlib import figure

H = 2.0
G = lambda u: 4 * u * u * math.exp(-2 * u)                      # the cloud, u from 0 to 5
MEAN = 1.5
grid = np.linspace(0, 40, 40001)
assert abs(sum(4 * u ** 3 * math.exp(-2 * u) for u in grid) * 0.001 - MEAN) < 1e-3


def cut(c, x, y, stand, tilt):
    """The cloud as a plate on a finger at `stand`, turned by `tilt` degrees round the finger."""
    a = math.radians(tilt)

    def at(u, v):
        p, q = 0.92 * (u - stand), v
        return x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)

    us = np.linspace(0, 5, 160)
    c.path([at(0, 0), *[at(u, 3.6 * G(u)) for u in us], at(5, 0)], closed=True, color=SQUARE, fill=tint(SQUARE, 0.75), width=1.3)
    c.path([at(-0.15, -0.04), at(5.15, -0.04)], color=INK, width=2.0)
    c.path([(x, y - 0.08), (x - 0.26, y - 0.75), (x + 0.26, y - 0.75)], closed=True, color=INK, fill=tint(GREY, 0.5), width=0.8, layer=FILL)


@figure("q1-03-average-is-a-balance", size=(W90, H), kind="drawing",
        alt="Two plates cut in the shape of a cloud with a high hill at the left and a long tail at the right, each on a pointed support. Left: the support stands a little to the right of the hill, and the plate is level. "
            "Right: the support stands under the top of the hill, and the plate falls down to the right.")
def balance(c):
    page(c, W90, H)
    cut(c, 2.2, 1.55, MEAN, 0)
    text(c, 2.2, 0.4, r"support at $\langle x\rangle$: level", RIGHT)
    sign(c, 5.1, 4.2, True)
    cut(c, 8.0, 1.9, 1.0, -13)
    text(c, 8.7, 0.4, "support under the top: it falls", WRONG)
    sign(c, 11.4, 4.2, False)
