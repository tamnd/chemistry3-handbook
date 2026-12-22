"""P2, Chapter 11, fig:ele-opening. Five coins, four wet cards and a red lamp that is lit; one cell of the stack."""

import math

from _p2_11 import COPPER, ZINC, plate

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

CARD = "#CDB98F"
RED = "#C8102E"
CELLS = 4                                  # the lamp needs about 1.7 V, and each cell gives a little more than 0.6 V


def coin(c, x, y, w, bare):
    """A coin from the side: a copper coat round zinc. The coat of the upper face is gone when bare."""
    plate(c, x, y, x + w, y + 0.09, COPPER, width=0.3)
    plate(c, x, y + 0.09, x + w, y + 0.26, ZINC, width=0.3)
    if not bare:
        plate(c, x, y + 0.26, x + w, y + 0.35, COPPER, width=0.3)
    return y + (0.26 if bare else 0.35)


def stack(c, x, y, w=2.1):
    for _ in range(CELLS):
        y = coin(c, x, y, w, True)
        plate(c, x + 0.08, y, x + w - 0.08, y + 0.2, CARD, width=0.3)
        y += 0.2
    return coin(c, x, y, w, False)


@figure("p2-11-opening", size=(FULL, 2.35), kind="drawing",
        alt="On the left a stack of five coins with four wet cards between them. The long wire of a red lamp touches the "
            "top coin and the short wire the bottom coin, and the lamp is lit. On the right one layer of the stack is "
            "large: a zinc face, a wet card and a copper face.")
def opening(c):
    x = 3.6
    top = stack(c, x, 0.0)
    c.segment((-0.2, -0.02), (x + 2.8, -0.02), color="muted", width=0.8)
    # the lamp stands to the left of the stack, with its long wire on the top coin
    lx, ly = 0.95, 2.75
    for r, k in ((1.15, 0.9), (0.8, 0.78)):
        c.circle((lx, ly + 0.45), r, color=None, fill=tint(RED, k), layer=BACK)
    dome = [(lx + 0.36 * math.cos(math.radians(a)), ly + 0.55 + 0.36 * math.sin(math.radians(a)))
            for a in range(0, 181, 6)]
    c.path([(lx - 0.36, ly), (lx + 0.36, ly), *dome], closed=True, width=0.7, fill=tint(RED, 0.25))
    plate(c, lx - 0.45, ly - 0.1, lx + 0.45, ly + 0.02, RED, 0.25, width=0.6)
    c.path([(lx + 0.18, ly - 0.1), (lx + 0.18, top + 0.03), (x + 0.7, top + 0.03)], width=0.9)
    c.path([(lx - 0.18, ly - 0.1), (lx - 0.18, 0.045), (x, 0.045)], width=0.9)
    c.text((x + 1.05, top + 0.4), "five coins")
    c.text((lx, ly + 1.85), "a red lamp (LED)")
    c.text((2.35, top - 0.3), "long wire", color="muted")
    c.text((2.35, 0.35), "short wire", color="muted")
    # one layer, larger
    X, W = 7.7, 2.8
    for y0, h, colour in ((0.25, 0.75, ZINC), (1.0, 0.95, CARD), (1.95, 0.45, COPPER)):
        plate(c, X, y0, X + W, y0 + h, colour)
    for y0, words in ((2.17, "copper face"), (1.47, "wet card"), (0.62, "zinc face")):
        c.text((X + W + 0.2, y0), words, pos="right", gap=0)
    c.text((X + W / 2, 2.85), "one of the four layers")
    c.segment((x + 2.15, 0.09), (X - 0.1, 0.25), color="muted", width=0.5, dash="dashed")
    c.segment((x + 2.15, 0.55), (X - 0.1, 2.4), color="muted", width=0.5, dash="dashed")
