"""F4, Chapter 6, fig:dep-answer-moves. The six crosses of the problem with the smallest number of exchanges for each."""

from _f4_06 import BAD, GOOD, MOVES, START, cross, cross_hand, exchanges, page

from chb.figlib import FULL, figure

WORDS = ("three round", "quarter turn", "half turn", "turned over", "two pairs", "one pair")


@figure("f4-06-answer-moves", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="The six crosses A to F with the count of exchanges. A: three groups go round, 2, the same. B: a quarter turn, 3, the "
            "mirror image. C: a half turn, 2, the same. D: turned over, 1, the mirror image. E: two pairs change places, "
            "2, the same. F: one pair, 1, the mirror image.")
def answer_moves(c):
    page(c, FULL, 2.6, low=0.75)
    for k, four in enumerate(MOVES):
        n, same = exchanges(four), cross_hand(four) == cross_hand(START)
        assert same == (n % 2 == 0)
        top, right, bottom, left = four
        x, y = 1.35 + 4.45 * (k % 3), 6.0 - 3.75 * (k // 3)
        cross(c, (x, y), [(left, right)], top, bottom, arm=0.62, end=1.05)
        c.text((x - 1.2, y + 1.1), "ABCDEF"[k])
        c.text((x + 2.2, y + 1.0), WORDS[k], color="mutedtext")
        c.text((x + 2.2, y + 0.5), f"{n} exchange" + ("s" if n > 1 else ""))
        c.text((x + 2.2, y - 0.55), "same" if same else "mirror image", color=GOOD if same else BAD)
