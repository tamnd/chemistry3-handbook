"""M1, Chapter 2, fig:gnt-ends. Two hundred units, once in ten chains and once in one."""

from _m1_02 import CHAIN, END, FULL, GREY, bold, figure, page, say, snake


@figure("m1-02-ends-on-a-chain", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Left: ten rows of twenty beads, each row a chain with two red ends, twenty red ends in all. Right: the same two hundred beads in one chain that goes to and fro, with two red ends.")
def ends(c):
    page(c, FULL, 2.35)
    for k in range(10):
        snake(c, 0.35, 4.95 - 0.46 * k, 20, 20, 0.305, 0.46, 0.085, True)
    snake(c, 7.25, 4.95, 200, 20, 0.305, 0.46, 0.085, True)
    say(c, 0.2, 5.55, bold("ten chains of 20"), pos="right", color=CHAIN)
    say(c, 7.1, 5.55, bold("one chain of 200"), pos="right", color=CHAIN)
    say(c, 6.25, 0.3, bold("20 ends"), pos="left", color=END)
    say(c, 13.15, 0.3, bold("2 ends"), pos="left", color=END)
    assert GREY
