"""M1, Chapter 1, fig:btl-stretched-to-scale. A stretched chain, one wave of blue light and a bacterium, all to one scale of length."""

import math

import numpy as np
from _m1_01 import ONE, WATER, page, tint, words

from chb.figlib import FULL, figure

CM = 11.6 / 2000                                          # centimetres on the page for one nanometre
CHAIN = 1000 * 0.255                                      # nm: two bonds of 0.154 nm along the chain, with the zigzag taken off


@figure("m1-01-stretched-chain-to-scale", size=(FULL, 1.85), kind="particles",
        alt="Three things above one scale from 0 to 2000 nanometres. The stretched chain is 255 nanometres long, one wave of blue light is 470, and the bacterium is 2000, eight times as long as the chain.")
def scale(c):
    page(c, FULL, 1.85)
    x = 0.9
    c.segment((x, 4.2), (x + CHAIN * CM, 4.2), color=ONE, width=2.4)
    words(c, x + CHAIN * CM + 0.2, 4.2, "a stretched chain, 255 nm", ONE, pos="right")
    u = np.linspace(0, 1, 60)
    c.path([(x + 470 * CM * a, 3.35 + 0.24 * math.sin(2 * math.pi * a)) for a in u], color=WATER, width=1.4)
    words(c, x + 470 * CM + 0.2, 3.35, "one wave of blue light, 470 nm", WATER, pos="right")
    c.rounded_rect(x, 1.55, x + 2000 * CM, 2.75, 0.59, fill=tint("#7A8F4B", 0.7), color="#7A8F4B", width=1.2)
    words(c, x + 1000 * CM, 2.15, "a bacterium, 2000 nm")
    c.segment((x, 1.05), (x + 2000 * CM, 1.05), color="ink", width=0.8)
    for n in (0, 500, 1000, 1500, 2000):
        c.segment((x + n * CM, 0.97), (x + n * CM, 1.13), color="ink", width=0.8)
        words(c, x + n * CM, 0.6, f"{n}" + (" nm" if n == 2000 else ""))
