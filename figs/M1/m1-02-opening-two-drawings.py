"""M1, Chapter 2, fig:gnt-opening. Rubber as a clump of small rings, and as one chain. Both have the same number of pieces."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, SOFT, bold, clump, figure, frame, page, say, snake, tint

N = 61


@figure("m1-02-opening-two-drawings", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two panels. Left, orange: a round crowd of 61 small rings that lie side by side and are not tied. Right, blue: one chain of 61 units that goes to and fro.")
def opening(c):
    page(c, FULL, 2.55)
    frame(c, 0.1, 0.15, 6.6, 6.35, SMALL, tint(SMALL, 0.95), 1.0)
    frame(c, 6.85, 0.15, 13.35, 6.35, CHAIN, tint(CHAIN, 0.95), 1.0)
    say(c, 0.4, 5.9, bold("a clump"), pos="right", color=SMALL, size="small")
    say(c, 7.15, 5.9, bold("a chain"), pos="right", color=CHAIN, size="small")
    clump(c, 3.35, 3.35, N, 0.2, 0.44)
    snake(c, 7.75, 5.2, N, 11, 0.47, 0.7, 0.14)
    say(c, 3.35, 0.6, "61 small molecules", color=GREY)
    say(c, 10.1, 0.6, "1 large molecule", color=GREY)
    assert SOFT
