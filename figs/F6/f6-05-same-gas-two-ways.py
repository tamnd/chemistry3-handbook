"""F6, Chapter 5, fig:tpo-two-ways. The air before, the spoiled air and the mended air, one dot for each half cubic inch. The dots of oxygen are counted from the air of today."""

import random

from _f6_05 import FULL, GLASS, GREY, SOURCE, box, figure, math, page, say


def spread(n, w, h, seed, tries=60):
    """n random places in a box of w times h. Each new one is the best of some tries: far from all the others."""
    rnd, out = random.Random(seed), []
    while len(out) < n:
        new = [(rnd.uniform(0, w), rnd.uniform(0, h)) for _ in range(tries)]
        out.append(max(new, key=lambda p: min((math.dist(p, q) for q in out), default=0)))
    assert min(math.dist(p, q) for i, p in enumerate(out) for q in out[:i]) > 0.235, "two dots touch"
    return out


@figure("f6-05-same-gas-two-ways", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Three boxes with dots. Before: 100 dots, 21 of them blue for oxygen, 50 cubic inches. After the metal took its part: "
            "84 dots, 5 of them blue, 42 cubic inches, in a lower box. Mended with 8 cubic inches from the powder: 100 dots, 21 "
            "blue.")
def same_gas_two_ways(c):
    page(c, FULL, 2.55)
    k = 4.0 / 100                                                 # cm of height for one dot
    for x, n, blue, title, inches in ((0.25, 100, 21, "before", "50"), (4.93, 84, 5, "after the metal", "42"), (9.6, 100, 21, "mended", "42 + 8")):
        box(c, x, 1.25, x + 3.6, 1.25 + k * n, "#F8FBFD", GLASS, 1.3)
        if n < 100:
            c.path([(x, 1.25 + k * n), (x, 5.25), (x + 3.6, 5.25), (x + 3.6, 1.25 + k * n)], color=GREY, width=0.8, dash="dashed")
        for i, (u, v) in enumerate(spread(n, 3.6 - 0.34, k * n - 0.34, seed=n + len(title))):
            colour = i < blue                                     # the places are random, so the first ones are as good as any
            c.circle((x + 0.17 + u, 1.42 + v), 0.115, n=18, color=SOURCE if colour else GREY, fill=SOURCE if colour else "white", width=0.7)
        say(c, x + 1.8, 5.75, rf"\textbf{{{title}}}")
        say(c, x + 1.8, 0.85, f"{inches} cubic inches")
        say(c, x + 1.8, 0.35, f"{blue} of {n} dots are oxygen", color=SOURCE)
    for x in (4.15, 8.83):
        c.arrow((x - 0.12, 3.2), (x + 0.6, 3.2), color=GREY, width=1.5)
