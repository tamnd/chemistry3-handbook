"""F7, Chapter 6, fig:chr-four-lines. The four lines of the proof, each with a small picture."""

from _f7 import RIGHT, page
from _f7_06 import KIND, SIX, TEX, hook, square, then, tint

from chb.figlib import FULL, figure


def stack(c, x, y, names, extra="", cell=0.86):
    """Six small boxes in a line, one for each picture in the sum."""
    for k, n in enumerate(names):
        square(c, (x + k * cell, y - 0.32), (x + (k + 0.88) * cell, y + 0.32), color=KIND[n[0]], fill=tint(KIND[n[0]], 0.85), width=1.0)
        c.label((x + (k + 0.44) * cell, y), (extra + r"\," if extra else "") + TEX[n], pos="center", size="small")


@figure("f7-06-proof-in-four-lines", size=(FULL, 2.7), kind="drawing",
        alt="Four lines. First six boxes with the six moves of ammonia, which is the sum. Second the move sigma 1 stands before each of the six. Third the six products: they are the same six moves in another order. Fourth the boxes put in order again, with a green hook: the same sum as at the start.")
def lines(c):
    page(c, FULL, 2.7)
    q = "s1"
    new = [then(q, r) for r in SIX]
    assert sorted(new) == sorted(SIX) and new != list(SIX)
    texts = ("the sum, one box for each move", "one more move $\\sigma_1$ on each", "multiplied: each move once", "in order: the same sum")
    for k, words in enumerate(texts):
        y = 6.05 - 1.6 * k
        c.label((0.45, y), str(k + 1), pos="center", color="mutedtext")
        stack(c, 0.95, y, new if k == 2 else SIX, TEX[q] if k == 1 else "", 1.2)
        c.text((10.75 if k < 3 else 10.9, y), words, size="small")
        if k < 3:
            c.arrow((4.5, y - 0.45), (4.5, y - 1.15), color="muted", width=1.2)
    hook(c, (8.45, 1.25), 0.2)
    assert RIGHT
