"""A2, Chapter 6, fig:cnm-rare. A hundred molecules with two carbon atoms; each atom is 13C with the chance 0.0107. Simulated with a fixed
seed that gives two molecules with one 13C, near the mean of 2.1 in a hundred."""

import random

from _a2 import CARBON, GREY, page, tint
from _a2_06 import words

from chb.figlib import FULL, figure

H = 2.0
SEED = 4
_r = random.Random(SEED)
HEAVY = [(_r.random() < 0.0107, _r.random() < 0.0107) for _ in range(100)]
assert sum(a != b for a, b in HEAVY) == 2 and not any(a and b for a, b in HEAVY)


@figure("a2-06-two-neighbours-rare", size=(FULL, H), aspect="auto", kind="particles",
        alt="A hundred small molecules, each of two dots joined by a line. Two of them have one dark dot, all other dots are pale. No molecule has two dark dots.")
def rare(c):
    page(c, FULL, H)
    for n, pair in enumerate(HEAVY):
        x, y = 0.65 + 0.64 * (n % 20), 4.65 - 0.85 * (n // 20)
        s = 1 if n % 2 else -1
        p, q = (x - 0.12, y - 0.17 * s), (x + 0.12, y + 0.17 * s)
        c.segment(p, q, color=GREY, width=1.2)
        for at, dark in zip((p, q), pair, strict=True):
            c.circle(at, 0.145, color=CARBON if dark else GREY, fill=CARBON if dark else tint(GREY, 0.85), width=0.6)
    words(c, 6.73, 0.35, "dark: $^{13}$C \\quad pale: $^{12}$C", "mutedtext")
