"""P2, Chapter 8, fig:pro-opening. Twelve cups of cabbage juice in a row, from red to yellow."""

from _p2_08 import CABBAGE, juice

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

GROUPS = (("red", 2), ("pink", 2), ("purple", 3), ("blue", 1), ("green", 2), ("yellow", 2))
W, STEP = 0.72, 1.12
assert sum(n for _, n in GROUPS) == 12


@figure("p2-08-opening", size=(FULL, 1.5), kind="drawing",
        alt="Twelve cups in a row, each with the same amount of juice. From left to right: two red, two pink, three "
            "purple, one blue, two green, two yellow. Lemon juice went into the first cup, vinegar into the second, "
            "tap water into the sixth, baking soda into the eighth, washing soda into the last.")
def opening(c):
    k = 0
    for words, n in GROUPS:
        first = k
        for _ in range(n):
            juice(c, k * STEP, 0, W, 1.15, CABBAGE[words])
            k += 1
        x0, x1 = first * STEP - 0.1, (k - 1) * STEP + W + 0.1
        c.segment((x0, -0.22), (x1, -0.22), color="muted", width=0.6)
        c.text(((x0 + x1) / 2, -0.52), words + "\\strut", color="muted")
    for cup, words in ((0, "lemon"), (1, "vinegar"), (5, "tap water"), (7, "baking soda"), (11, "washing soda")):
        x = cup * STEP + W / 2
        c.segment((x, 1.62), (x, 1.05), color="muted", width=0.5, arrow="->")
        c.text((x + {0: -0.15, 1: 0.25}.get(cup, 0), 1.86), words + "\\strut")
