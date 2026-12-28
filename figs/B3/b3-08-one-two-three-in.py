"""B3, Chapter 8, fig:cdn-letters-in. The first words of insulin with none, one, two and three letters put in, four letters apart. Computed with data/B3/genetic-code."""

from _b3 import GREY, RIGHT, page
from _b3_01 import words
from _b3_08 import CODE, beads, word_strip
from chb.figlib import FULL, figure

TEXT, PUT = "AUGGCCCUGUGGAUGCGCCUCCUG", "GAU"


def put_in(n, gap=4):
    """The message with n letters more, and the places of the new letters."""
    text, at = TEXT, []
    for k in range(n):
        p = 4 + k * (gap + 1)
        text = text[:p] + PUT[k] + text[p:]
        at.append(p)
    return text, at


@figure("b3-08-one-two-three-in", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Four rows. The message without a new letter gives M A L W M R L L. With one letter in, all words after it change: M G P V D A P P. With two in: M G P S G C A S. With three in, five beads stand at the start, M G P S G, and then M R L L comes back.")
def one_two_three(c):
    page(c, FULL, 3.55)
    for n in range(4):
        y = 8.3 - 2.2 * n
        text, at = put_in(n)
        words(c, 0.1, y, ("none", "one in", "two in", "three in")[n], "right")
        mid = word_strip(c, 1.65, y, text, w=0.43, hot=at, frames=False)
        shift = len(text) - len(TEXT)
        for i, m in enumerate(mid):
            right = 3 * i + 3 <= 4 or (shift % 3 == 0 and 3 * i > (at[-1] if at else -1))
            a, b, low = m - 0.6, m + 0.6, y - 0.45
            c.path([(a, low + 0.12), (a, low), (b, low), (b, low + 0.12)], color=RIGHT if right else GREY, width=2.0 if right else 0.9)
        beads(c, mid[0], y - 0.9, "".join(CODE[text[i:i + 3]] for i in range(0, len(text) - 2, 3)), step=1.29, r=0.33)
