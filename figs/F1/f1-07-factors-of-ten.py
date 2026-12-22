"""F1, Chapter 7, fig:req-factors-of-ten. The bottle on a scale of time: each factor of ten takes the same 20 hours."""

import math

from _f1_07 import A, B, K2

from chb.figlib import FULL, figure, tint

MARKS = [math.log(10 ** n) / K2 for n in range(4)]
assert [round(t, 1) for t in MARKS] == [0.0, 20.0, 39.9, 59.9] and round(math.log2(10), 2) == 3.32
W = 18.6 / MARKS[3]


@figure("f1-07-factors-of-ten", size=(FULL, 1.75), kind="drawing",
        alt="A scale of time from 0 to 60 hours. Above it are three equal brackets of 20 hours, from 100 percent to 10, from 10 to 1 and from 1 to 0.1 percent. "
            "Below it are nine equal steps of 6 hours, one for each half-life.")
def factors_of_ten(c):
    for i, (a, b) in enumerate(zip(MARKS, MARKS[1:])):
        c.polygon([(a * W, 0), (b * W, 0), (b * W, 0.9), (a * W, 0.9)], fill=tint(B, (0.55, 0.72, 0.87)[i]), color=B, width=1.0)
        c.text(((a + b) / 2 * W, 0.45), "20 h", pos="center")
    for t, words in zip(MARKS, (r"100 \%", r"10 \%", r"1 \%", r"0.1 \%")):
        c.segment((t * W, 0.9), (t * W, 1.35), color=B, width=1.2)
        c.text((t * W, 1.45), words, pos="above", gap=0, color=B)
    step = math.log(2) / K2
    for n in range(9):
        c.path([(n * step * W + 0.06, -0.35), (n * step * W + 0.06, -0.65), ((n + 1) * step * W - 0.06, -0.65), ((n + 1) * step * W - 0.06, -0.35)], color=A, width=1.0)
        c.text(((n + 0.5) * step * W, -0.8), "6 h", pos="below", gap=0, size="small", color=A)
    c.text((0, -1.95), "one half-life each", pos="right", gap=0, color=A)
    c.text((0, 2.75), "share that is left", pos="right", gap=0, color=B)
    c.view(-0.8, 19.6, -2.4, 3.1)
