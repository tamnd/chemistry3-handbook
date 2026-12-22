"""P2, Chapter 6, fig:fas-problem-bars. For a problem: three measured rates, from which the reader finds the two orders."""

from _p2_06 import MARK

from chb.figlib import FULL, figure

GLASSES = ((1, 1), (2, 1), (1, 3))                     # A and B, in units of the first mixture
RATES = [2.0 * a ** 2 * b for a, b in GLASSES]         # order two in A and one in B
assert RATES == [2.0, 8.0, 6.0]


@figure("p2-06-problem-bars", size=(FULL, 1.5), kind="graph",
        alt="Three bars of rate. With 1 of A and 1 of B the rate is 2.0. With 2 of A and 1 of B it is 8.0. With 1 of A "
            "and 3 of B it is 6.0.")
def problem_bars(c):
    c.label((1.0, 6.4), r"\mathrm{A}", pos="center")
    c.label((3.0, 6.4), r"\mathrm{B}", pos="center")
    c.text((5.0, 6.4), "rate", pos="right", gap=0)
    for i, ((a, b), r) in enumerate(zip(GLASSES, RATES, strict=True)):
        y = 4.8 - 1.9 * i
        c.label((1.0, y), str(a), pos="center")
        c.label((3.0, y), str(b), pos="center")
        x = 5.0 + 2.4 * r
        c.path([(5.0, y - 0.6), (x, y - 0.6), (x, y + 0.6), (5.0, y + 0.6)], closed=True, color=MARK, fill=MARK, width=0.5)
        c.label((x + 0.2, y), f"{r:.1f}", pos="right", gap=1)
    c.segment((5.0, 0.1), (5.0, 5.7), color="muted", width=0.7)
    c.view(0, 28, -0.1, 7.0)
