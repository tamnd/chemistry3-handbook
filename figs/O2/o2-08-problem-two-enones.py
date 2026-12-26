"""O2, Chapter 8, fig:mic-problem-two-enones. Two enones for a problem."""

from _o2_08 import FULL, chain, figure, page, panel, say

W, H = 0.9 * FULL, 1.45


@figure("o2-08-problem-two-enones", size=(W, H), aspect="auto", kind="structure",
        alt="Left, CH3-CH=CH-CO-CH3 with the two parts of the chain on opposite sides of the C=C. Right, (CH3)2C=CH-CO-CH3.")
def two(c):
    page(c, W, H)
    w = 2.54 * W
    for k, (line, words) in enumerate((("C C = C C(=O) C", "pent-3-en-2-one"), ("C C(C) = C C(=O) C", "4-methylpent-3-en-2-one"))):
        x0 = 0.05 + (w / 2) * k
        panel(c, x0, 0.05, x0 + w / 2 - 0.1, 2.54 * H - 0.05)
        chain(c, line, x0 + w / 4, 2.1, 0.86, shade=False)
        say(c, x0 + w / 4, 0.42, words, "mutedtext")
