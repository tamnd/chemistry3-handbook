"""I2, Chapter 10, fig:stb-check-seats, for @chk:stb-four-seats. Four chairs, the first guest is on the way. The figure gives no answer."""
from _i2 import STRUT, page

from chb.figlib import FULL, figure

H = 1.4


@figure("i2-10-check-how-many-seats", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four empty chairs in a row, numbered 1 to 4, and four guests on the left who come one by one.")
def four(c):
    page(c, FULL, H)
    for k in range(4):
        c.circle((3.1 - 0.75 * k, 1.75), 0.26, fill="#1D4ED8", color="#1D4ED8", width=0.8)
        c.label((3.1 - 0.75 * k, 1.75), str(k + 1), pos="center", gap=0, color="white", size="footnotesize", tick=True)
    c.arrow((3.7, 1.75), (5.4, 1.75), color="#0F6868", width=1.8)
    c.text((1.98, 0.75), STRUT + "guests", gap=0, color="mutedtext")
    for k in range(4):
        x = 6.3 + 1.75 * k
        c.path([(x, 1.0), (x, 3.0)], color="#475569", width=2.0)
        c.path([(x, 1.9), (x + 0.95, 1.9), (x + 0.95, 1.0)], color="#475569", width=2.0)
        c.label((x + 0.48, 0.6), str(k + 1), pos="center", gap=0, color="mutedtext")
