"""O3, Chapter 9, fig:cuh-misconception-count-heads. The vote counts heads, the traffic counts who leaves."""

from _o3_09 import A_INK, B_INK, PB, model, page, say, shape, two

from chb.figlib import FULL, figure

assert round(1 * 45 / (9 * 1)) == 5


@figure("o3-09-misconception-count-heads", size=(FULL, 2.55), kind="drawing",
        alt="On the left, the vote: nine molecules A and one molecule B, each with one voice, and A wins with 9 to 1. On the right, the "
            "traffic: the same ten molecules, a thin arrow from the nine A and a thick arrow from the one B, and B wins with 5 to 1.")
def views(c):
    page(c, FULL, 2.55)
    (a, y0, w, h), (b, _, _, _) = two(c, 0.1, 0.75, 13.2, 4.9, ["the vote", "the traffic, wide door"], between=0.5)
    for x in (a, b):
        for k in range(9):
            shape(c, x + 0.75 + 1.0 * (k % 3), y0 + 4.2 - 0.62 * (k // 3), "A", 0.24)
        shape(c, x + 5.0, y0 + 3.6, "B", 0.24)
    say(c, a + 1.75, y0 + 1.75, "9 voices", color=A_INK)
    say(c, a + 5.0, y0 + 1.75, "1 voice", color=B_INK)
    say(c, a + w / 2, y0 + 0.5, "A wins, 9 to 1.")
    c.arrow((b + 0.7, y0 + 2.5), (b + 0.7, y0 + 1.45), color=A_INK, width=1.0)
    c.arrow((b + 5.0, y0 + 2.9), (b + 5.0, y0 + 1.45), color=B_INK, width=5.0)
    say(c, b + 0.9, y0 + 2.0, r"$9 \times 1 = 9$", pos="right", color=A_INK)
    say(c, b + 4.7, y0 + 2.0, r"$1 \times 45 = 45$", pos="left", color=B_INK)
    say(c, b + w / 2, y0 + 0.5, PB + " wins, 5 to 1.")
    model(c, 13.3, 0.3)
