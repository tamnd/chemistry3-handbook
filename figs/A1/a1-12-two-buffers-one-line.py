"""A1, Chapter 12, fig:elc-two-buffers. The line through two buffers, and a sample between them."""

from _a1_12 import ANALYTE, RIGHT, STRUT, W, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A, B, X = (4.01, 172.0), (6.86, 5.4), 91.0
SLOPE = (A[1] - B[1]) / (B[0] - A[0])
AT = A[0] + (A[1] - X) / SLOPE
assert f"{SLOPE:.2f} {AT:.2f}" == "58.46 5.40"


@figure("a1-12-two-buffers-one-line", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The voltage of a stick against the pH. Two dots, 172.0 mV at pH 4.01 and 5.4 mV at pH 6.86, and the falling line through them. A dashed way goes from 91.0 mV to the line and down to "
            "pH 5.40.")
def two(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (3, 8), (-50, 200), box=(1.6, 1.1, W - 0.6, 5.9))
    f.axes("", "", xticks=range(3, 9), yticks=range(-50, 201, 50), grid=True)
    c.text((W - 0.6, 0.3), "pH", pos="left", gap=0)
    c.text((1.6, 6.35), "mV", pos="right", gap=0)
    line = lambda p: A[1] - SLOPE * (p - A[0])
    c.path(f.fn(line, 3.6, 7.8), color=RIGHT, width=1.8)
    c.path([f(3, X), f(AT, X), f(AT, -50)], color=ANALYTE, width=1.3, dash="dashed")
    for p, v in (A, B):
        dot(c, *f(p, v), RIGHT, 0.12)
    c.text(f(*A), STRUT + "buffer 4.01: 172.0 mV", pos="right", gap=8, color=RIGHT)
    c.text(f(*B), STRUT + "buffer 6.86: 5.4 mV", pos="above right", gap=5, color=RIGHT)
    dot(c, *f(AT, X), ANALYTE, 0.12)
    c.text(f(AT, X), STRUT + "the sample: 91.0 mV, so pH 5.40", pos="right", gap=8, color=ANALYTE)
