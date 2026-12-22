"""F4, Chapter 2, fig:sym-state. One formula and three states, with the letter in brackets for each."""

import math

import numpy as np
from _f4_signs import MARK, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 3.6, 2.55


def ice():
    """Rings of six, as in a layer of ice: a honeycomb with an open middle."""
    a, out = 0.46, []
    for j in range(-1, 8):
        for i in range(-1, 8):
            for dy in (0.0, a):
                x, y = (i + 0.5 * (j % 2)) * a * math.sqrt(3), 1.5 * a * j + dy
                if 0.3 < x < W - 0.3 and 0.3 < y < H - 0.25:
                    out.append((x, y))
    return out


def crowd(n, apart, seed):
    """n places by chance, none nearer to another than apart."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(200000):
        p = (rng.uniform(0.33, W - 0.33), rng.uniform(0.33, H - 0.33))
        if all(math.dist(p, q) >= apart for q in out):
            out.append(p)
        if len(out) == n:
            return out
    raise ValueError("no room")


@figure("f4-02-state-letters", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Three boxes of water molecules. H2O with the letter s: ice, molecules in open rings. H2O with the letter l: water, molecules "
            "close together without order. H2O with the letter g: vapour, two molecules far apart.")
def state_letters(c):
    page(c, FULL, 1.75)
    for k, (letter, name, at) in enumerate((("s", "ice, a solid", ice()), ("l", "water, a liquid", crowd(27, 0.41, 5)),
                                            ("g", "vapour, a gas", [(0.8, 0.7), (2.7, 1.8)]))):
        x0, y0 = 0.35 + 4.55 * k, 1.35
        ch.box(c, x0, y0, x0 + W, y0 + H)
        rng = np.random.default_rng(k)
        for x, y in at:
            ch.molecule(c, (x0 + x, y0 + y), "H2O", r=0.155, turn=float(rng.uniform(0, 360)))
        c.label((x0 + W / 2, 0.92), rf"{ch.tex('H2O')}(\mathrm{{{letter}}})", pos="center", color=MARK)
        c.text((x0 + W / 2, 0.35), STRUT + name)
