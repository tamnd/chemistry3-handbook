"""B3, Chapter 12, fig:pcr-one-in-two. Three molecules are dealt out to four glasses, six times, with a fixed seed."""

import random

from _b3 import GREY, WRONG, note
from _b3_01 import panel, words
from _b3_12 import page, tube
from chb.figlib import FULL, figure


def deals(n=6, seed=35):
    rng = random.Random(seed)
    return [[rng.randrange(4) for _ in range(3)] for _ in range(n)]


@figure("b3-12-one-in-two-glasses", size=(FULL, 3.2), aspect="auto", kind="particles",
        alt="Six panels with four tubes each. Three red dots lie in the tubes by chance. In most panels one or two of the four tubes stay empty and are marked with no. Under each panel stands how many of the four say yes.")
def one_in_two(c):
    page(c, FULL, 3.2)
    for k, deal in enumerate(deals()):
        x, y = 0.1 + 4.52 * (k % 3), 4.35 - 3.75 * (k // 3)
        panel(c, x, y, x + 4.36, y + 3.6, GREY, 0.96)
        for g in range(4):
            u, have = x + 0.62 + 1.04 * g, deal.count(g)
            tube(c, u, y + 1.05, 0.8, 1.7, 0.66, glow=0.45 if have else 0)
            for j in range(have):
                c.circle((u + (0, -0.16, 0.17)[j], y + 1.75 + (0, 0.22, 0.13)[j]), 0.085, fill=WRONG, color="#7F1D1D", width=0.6)
            words(c, u, y + 0.75, "yes" if have else "no", colour="#15803D" if have else GREY)
        words(c, x + 2.18, y + 0.28, f"{len(set(deal))} of 4 say yes")
        words(c, x + 2.18, y + 3.3, f"deal {k + 1}", colour="mutedtext")
    note(c, 13.4, 0.28, "simulated")
