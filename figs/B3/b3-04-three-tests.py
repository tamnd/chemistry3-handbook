"""B3, Chapter 4, fig:rpl-three-tests. A hundred million letters and three gates with the shares of a review (Fijalkowska 2012): 1000, 10 and 0.01 wrong letters are left. The moving figure is interactive/three-tests."""

from _b3 import WRONG, page, tint
from _b3_01 import panel, words
from _b3_04 import HOLD
from chb.figlib import FULL, figure

LETTERS = 1e8
GATES = (("the pocket", 1e-5, "1 in 100,000"), ("the second look", 1e-2, "1 in 100"), ("the repair", 1e-3, "1 in 1000"))


@figure("b3-04-three-tests", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three gates in a row. Behind the first one stands a field of 1000 red dots, behind the second one 10 dots, and behind the third one a single pale dot with a broken edge.")
def three_tests(c):
    page(c, FULL, 2.75)
    left, n = [], LETTERS
    for _, share, _ in GATES:
        n *= share
        left.append(n)
    if [round(v, 6) for v in left] != [1000, 10, 0.01]:
        raise ValueError("the numbers of the caption do not come out")
    words(c, 0.95, 4.25, "100 million")
    words(c, 0.95, 3.8, "letters")
    for k, (name, _, passes) in enumerate(GATES):
        x = 2.15 + 3.95 * k
        c.polygon([(x, 1.75), (x + 0.32, 1.75), (x + 0.32, 6.1), (x, 6.1)], fill=HOLD, color=None)
        c.polygon([(x - 0.02, 3.85), (x + 0.34, 3.85), (x + 0.34, 4.15), (x - 0.02, 4.15)], fill="white", color=None)
        words(c, x + 0.16, 6.45, name, colour=HOLD)
        words(c, x + 0.16, 1.35, passes, colour="mutedtext")
        a = x + 0.62
        panel(c, a, 2.2, a + 2.72, 5.8, WRONG, 0.97)
        if k == 0:
            for i in range(40):
                for j in range(25):
                    c.circle((a + 0.18 + 2.36 * i / 39, 2.95 + 2.6 * j / 24), 0.022, fill=WRONG, color=None)
        elif k == 1:
            for u, v in ((1, 8), (3, 3), (4, 7), (6, 9), (7, 1), (9, 6), (0, 4), (2, 0), (5, 5), (8, 3)):
                c.circle((a + 0.35 + 2.02 * u / 9, 3.15 + 2.3 * v / 9), 0.07, fill=WRONG, color=None)
        else:
            c.circle((a + 1.36, 4.2), 0.12, fill=tint(WRONG, 0.85), color=WRONG, width=0.9, dash="dashed")
            words(c, a + 1.36, 3.6, "in 1 of 100 batches", colour="mutedtext")
        words(c, a + 1.36, 2.5, ("1000 wrong", "10 wrong", "0.01 wrong")[k])
    words(c, 13.3, 0.55, "one wrong letter in ten billion", "left")
