"""M1, Chapter 3, fig:avg-problem-five. Five chains for a problem."""

from _m1_03 import FULL, GREY, bead, figure, page, say, straight, tint

CHAINS = (1, 2, 3, 4, 10)
assert sum(CHAINS) == 20 and sum(n * n for n in CHAINS) == 130


@figure("m1-03-problem-five-chains", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five chains of beads one below the other, with 1, 2, 3, 4 and 10 beads. A note says that one bead is 10 kilograms per mole.")
def five(c):
    page(c, FULL, 1.75)
    for k, n in enumerate(CHAINS):
        y = 3.95 - 0.82 * k
        say(c, 0.4, y, "ABCDE"[k], color=GREY)
        straight(c, 1.2, y, n, 0.72, 0.23)
    c.circle((9.6, 3.95), 0.23, n=30, color=GREY, fill=tint(GREY, 0.6), width=0.9)
    say(c, 10.05, 3.95, "one bead: 10 kg/mol", pos="right", color=GREY)
    assert bead
