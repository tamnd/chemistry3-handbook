"""M1, Chapter 3, fig:avg-ends. Chains of different lengths have two ends each, and a branch brings one more."""

from _m1_03 import FULL, GREY, NUM, WRONG, bold, figure, page, say, tint

CHAINS = [4, 14, 8]


def end(c, x, y, ink=NUM):
    c.circle((x, y), 0.19, n=22, color=ink, fill=ink, width=0.8)


@figure("m1-03-ends-count-too", size=(FULL, 2.15), aspect="auto", kind="particles",
        alt="Three chains of 4, 14 and 8 beads without branches. Each has two filled ends, so there are six ends for three chains. Below them a chain with one branch has three ends.")
def ends(c):
    page(c, FULL, 2.15)
    y, step = 4.95, 0.48
    for n in CHAINS:
        c.segment((0.5, y), (0.5 + (n - 1) * step, y), color=GREY, width=1.2)
        for k in range(1, n - 1):
            c.circle((0.5 + k * step, y), 0.13, n=16, color=GREY, fill=tint(GREY, 0.75), width=0.7)
        end(c, 0.5, y)
        end(c, 0.5 + (n - 1) * step, y)
        y -= 0.78
    say(c, 8.0, 4.6, bold("3 chains, 6 ends"), pos="right", color=NUM, size="small")
    say(c, 8.0, 4.0, ["Half of the ends", "is the number of chains."], pos="right")
    c.segment((0.3, 2.35), (13.2, 2.35), color="#E5E7EB", width=0.8)
    y = 0.65
    c.segment((0.5, y), (0.5 + 11 * step, y), color=GREY, width=1.2)
    bx = 0.5 + 5 * step
    c.segment((bx, y), (bx, y + 2 * step), color=GREY, width=1.2)
    for k in range(1, 11):
        c.circle((0.5 + k * step, y), 0.13, n=16, color=GREY, fill=tint(GREY, 0.75), width=0.7)
    c.circle((bx, y + step), 0.13, n=16, color=GREY, fill=tint(GREY, 0.75), width=0.7)
    end(c, 0.5, y)
    end(c, 0.5 + 11 * step, y)
    end(c, bx, y + 2 * step, WRONG)
    say(c, 8.0, 1.4, bold("1 chain, 3 ends"), pos="right", color=WRONG, size="small")
    say(c, 8.0, 0.85, "A branch spoils the count.", pos="right")
