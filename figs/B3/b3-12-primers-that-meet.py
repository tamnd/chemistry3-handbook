"""B3, Chapter 12, fig:pcr-meet. Two copies of the left primer of Table H, paired over their last four letters and paired in the middle."""

from _b3 import GREY, RIGHT, WRONG, cross, hook
from _b3_01 import words
from _b3_12 import GLOW, page, tile
from _b3_numbers import PARTNER, TO_THE_LEFT
from chb.figlib import FULL, figure

P = 0.36


def lie(c, x, y, text, over):
    """The upper copy begins at x; its last letters lie over the last ones of the other copy, which is written from right to left."""
    n = len(text)
    shift = n - over
    low = {shift + k: text[n - 1 - k] for k in range(n)}
    for v, a, b in ((y, 0, n - 1), (y - 0.75, shift, shift + n - 1)):
        c.segment((x + P * a, v), (x + P * b, v), color="#475569", width=1.2)
    pairs = 0
    for k in range(n):
        if k in low and PARTNER[text[k]] == low[k]:
            pairs += 1
            c.segment((x + P * k, y), (x + P * k, y - 0.75), color="#475569", width=1.6)
    for k in range(n):
        tile(c, x + P * k, y, text[k], 0.32)
        tile(c, x + P * (shift + k), y - 0.75, low[shift + k], 0.32)
    c.text((x - 0.2, y), r"$5^\prime$", pos="left", gap=1)
    c.text((x + P * (shift + n - 1) + 0.2, y - 0.75), r"$5^\prime$", pos="right", gap=1)
    return x + P * (n - 1), x + P * shift, pairs


@figure("b3-12-primers-that-meet", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two pictures of two equal strands of 19 letters that run in opposite directions. Above they overlap over their last four letters, GTAC with CATG, and a green arrow shows how each can be written on along the other. Below they overlap over almost their whole length. Eight pairs lie in the middle, and the two 3 prime ends hang free with a red cross.")
def meet(c):
    page(c, FULL, 2.6)
    text = TO_THE_LEFT[0]
    e, s, pairs = lie(c, 0.75, 5.55, text, 4)
    if pairs != 4:
        raise ValueError("the ends do not pair")
    c.arrow((e + 0.3, 5.55), (e + 1.7, 5.55), color=GLOW, width=1.8)
    c.arrow((s - 0.3, 4.8), (s - 1.7, 4.8), color=GLOW, width=1.8)
    hook(c, 0.55, 4.55)
    words(c, 0.95, 4.55, "each end can be written on", "right", RIGHT)
    e, s, pairs = lie(c, 3.2, 2.35, text, 20)
    if pairs != 8:
        raise ValueError(f"{pairs} pairs in the middle")
    words(c, e + 0.35, 2.95, "$3^\\prime$ end, free", "center", GREY)
    words(c, s - 0.35, 1.05, "$3^\\prime$ end, free", "center", GREY)
    cross(c, 0.55, 0.45)
    words(c, 0.95, 0.45, "eight pairs, but nothing to write on", "right", WRONG)
