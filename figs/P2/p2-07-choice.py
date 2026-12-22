"""P2, Chapter 7, fig:cat-choice. 100 molecules of the example: without the catalyst 1 becomes C, with it nearly all."""

from _p2_07 import MARK, PEROXIDE

from chb.figlib import WIDE, figure

FAST = 1_000_000
C_PART = FAST / (FAST + 99)
assert round(100 * C_PART) == 100 and round(1e4 * (1 - C_PART)) == 1


@figure("p2-07-choice", size=(WIDE, 1.95), kind="particles",
        alt="Two groups of 100 dots. Without the catalyst 99 are open rings for B and one is a full dot for C. With the catalyst all 100 are full dots for C.")
def choice(c):
    for x0, full, words in ((0, 1, "no catalyst: 99 B, 1 C"), (7.0, 100, "with the catalyst: 100 C")):
        for i in range(100):
            p = (x0 + 0.5 * (i % 10), 4.5 - 0.5 * (i // 10))
            hit = full == 100 or i == 57
            c.circle(p, 0.17, color=MARK if hit else PEROXIDE, width=0.9, fill=MARK if hit else "white")
        c.text((x0 + 2.25, -0.65), words, pos="center")
