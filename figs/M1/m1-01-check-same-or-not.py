"""M1, Chapter 1, fig:btl-check-same-or-not. Four pairs of things."""

from _m1_01 import page, panel, things, words

from chb.figlib import FULL, figure

PAIRS = (("bottle", 0.72, "bottle, 1", "jacket", 0.72, "fleece jacket"), ("bucket", 1.0, "bucket, 2", "bag", 0.8, "bag, 4"),
         ("clear cup", 1.05, "clear cup, 6", "foam cup", 1.05, "foam cup, 6"), ("bottle", 0.72, "bottle, 1", "cap", 1.1, "its cap, 5"))


@figure("m1-01-check-same-or-not", size=(FULL, 2.95), kind="drawing",
        alt="Four panels. 1: a drink bottle with a 1 and a fleece jacket. 2: a bucket with a 2 and a bag with a 4. 3: a clear cup with a 6 and a foam cup with a 6. 4: a drink bottle with a 1 and its cap with a 5.")
def pairs(c):
    page(c, FULL, 2.95)
    for k, (a, sa, ta, b, sb, tb) in enumerate(PAIRS):
        x, y = 0.2 + 6.65 * (k % 2), 3.85 - 3.65 * (k // 2)
        panel(c, x, y, x + 6.4, y + 3.4, k=0.97)
        words(c, x + 0.35, y + 3.05, str(k + 1), "accent")
        things(c, a, x + 1.8, y + 0.95, sa)
        things(c, b, x + 4.7, y + 0.95, sb)
        words(c, x + 1.8, y + 0.45, ta)
        words(c, x + 4.7, y + 0.45, tb)
