"""P5, Chapter 7, fig:ram-steps-of-two. The turning levels of nitrogen, four steps of two, and their four lines."""

from _p5 import STRUT, TURN, page
from _p5_07 import B_N2

from chb.figlib import figure

LINES = [4 * B_N2 * (j + 1.5) for j in range(4)]
assert [round(x, 1) for x in LINES] == [11.9, 19.9, 27.9, 35.8]


@figure("p5-07-steps-of-two", size=(5.3, 3.2), kind="energy-profile",
        alt="Six levels with J from 0 to 5, whose distances grow upward. Four arrows go up by two levels each: 0 to 2, 1 to 3, 2 to 4 and 3 to 5. Below, a scale from the lamp to 40 with four lines at 11.9, 19.9, 27.9 and 35.8. The first gap is 6 B, the others are 4 B.")
def steps(c):
    page(c, 5.3, 3.2)
    fy, fx = lambda j: 3.05 + j * (j + 1) * 0.15, lambda s: 1.4 + s * 0.27
    for j in range(6):
        c.segment((1.4, fy(j)), (11.6, fy(j)), width=1.3)
        c.text((11.7, fy(j)), rf"$J = {j}$", pos=(0 if j > 1 else -8 if j == 0 else 8), size="small", gap=1)
    for j, s in enumerate(LINES):
        x = fx(s)
        c.arrow((x, fy(j)), (x, fy(j + 2)), color=TURN, width=1.5)
        c.segment((x, 2.95), (x, 2.2), color="light", width=0.7, dash="dotted")
        c.segment((x, 1.1), (x, 2.0), color=TURN, width=2.0)
        c.text((x, 1.0), STRUT + f"{s:.1f}", pos="below", size="small", gap=0)
    c.segment((1.4, 1.1), (12.0, 1.1), width=0.8)
    c.segment((1.4, 1.1), (1.4, 2.0), width=3.4)
    c.text((1.4, 1.0), STRUT + "lamp", pos="below", size="small", gap=0)
    ends = [0, *LINES]
    for k, (p, q) in enumerate(zip(ends, ends[1:], strict=False)):
        c.arrow((fx(p) + 0.05, 1.55), (fx(q) - 0.05, 1.55), width=0.8, both=True)
        c.text(((fx(p) + fx(q)) / 2, 1.57), r"$6\tilde B$" if k == 0 else r"$4\tilde B$", pos="above", size="small", gap=1)
    c.text((13.2, 0.95), STRUT + "cm$^{-1}$", pos=-155, size="small", gap=0)
