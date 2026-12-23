"""S1, Chapter 3, fig:fee-problem-soft-or-hard. Six things: which are soft, and which are hard?"""

from _s1 import card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"
SIX = (("towel", "cloth"), ("stone", "stone"), ("pan", "metal"), ("shirt", "cloth"), ("plate", "pottery"), ("sponge", "sponge"))


@figure("s1-03-problem-soft-or-hard", size=(FULL, 2.7), kind="drawing",
        alt="Six cards in two rows: a towel, a stone and a pan of metal. Under them a shirt, a plate of pottery and a yellow sponge.")
def soft_or_hard(c):
    page(c, FULL, 2.7)
    for k, (n, m) in enumerate(SIX):
        x, y = 0.05 + 4.5 * (k % 3), 3.47 - 3.42 * (k // 3)
        a = card(c, x, y, x + 4.36, y + 3.3)
        thing(a.sub((-0.4, 0.4) if n == "pan" else (0, {"stone": 0.45, "sponge": 0.5, "plate": 0.2}.get(n, 0)), 1.0), n, m)
