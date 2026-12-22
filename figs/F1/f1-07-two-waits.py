"""F1, Chapter 7, fig:req-two-waits. The mean time to C as two waits in a row, for four pairs of constants."""

from _f1_07 import A, B

from chb.figlib import FULL, figure, tint

ROWS = ((1, 10), (10, 1), (1, 1), (1, 100))
assert [round(1 / p + 1 / q, 2) for p, q in ROWS] == [1.1, 1.1, 2.0, 1.01] and round(1 / 1.1, 2) == 0.91
W = 6.4


@figure("f1-07-two-waits", size=(FULL, 2.3), kind="graph",
        alt="Four rows of bars, each with the wait as A and then the wait as B. For 1 and 10 per hour the row is 1 hour and 0.1 hours long, for 10 and 1 it is 0.1 and 1. "
            "Both are 1.1 hours. For 1 and 1 it is 2 hours, and for 1 and 100 it is 1.01 hours.")
def two_waits(c):
    c.text((-0.4, 5.05), "constants, 1/h", pos="left", gap=0, size="small")
    for i, (p, q) in enumerate(ROWS):
        y = 3.75 - 1.15 * i
        u, v = W / p, W / p + W / q
        c.polygon([(0, y), (u, y), (u, y + 0.75), (0, y + 0.75)], fill=tint(A, 0.5), color=A, width=1.0)
        c.polygon([(u, y), (v, y), (v, y + 0.75), (u, y + 0.75)], fill=tint(B, 0.5), color=B, width=1.0)
        c.text((-0.4, y + 0.37), f"{p} and {q}", pos="left", gap=0)
        c.text((v + 0.3, y + 0.37), f"{1 / p + 1 / q:.2f} h".replace("1.10", "1.1").replace("2.00", "2"), pos="right", gap=0)
    c.text((W / 2, 4.12), "waits as A", pos="center", color="ink", size="small")
    c.text((W / 10 + W / 2, 2.97), "waits as B", pos="center", color="ink", size="small")
    c.segment((0, -0.1), (0, 4.8), width=1.0)
    c.view(-4.6, 15.6, -0.3, 5.4)
