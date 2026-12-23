"""P3, Chapter 10, fig:mix-measure-vapour. The idea of a measurement of the pressure and of both compositions."""

from _p3 import page
from _p3_10 import FIRST, SECOND, ball, tint
from _p3_ideas import box

from chb.figlib import FULL, figure

H = 2.9


@figure("p3-10-measure-vapour", size=(FULL, H), kind="drawing",
        alt="A closed vessel in a bath, with a liquid of two substances below and their vapour above. A gauge at the top reads the total pressure p. A small sample of "
            "the vapour goes to a box with the word y, and a small sample of the liquid to a box with the letter x.")
def measure(c):
    page(c, FULL, H)
    c.path([(0.6, 3.9), (0.6, 0.6), (6.4, 0.6), (6.4, 3.9)], closed=True, color=None, fill=tint(SECOND, 0.9))
    c.path([(0.6, 4.4), (0.6, 0.6), (6.4, 0.6), (6.4, 4.4)], width=1.1)
    c.path([(1.7, 1.0), (5.3, 1.0), (5.3, 5.6), (1.7, 5.6)], closed=True, fill="white", width=1.3)
    c.path([(1.7, 1.0), (5.3, 1.0), (5.3, 2.9), (1.7, 2.9)], closed=True, color=None, fill=tint(FIRST, 0.85))
    c.path([(1.7, 5.6), (1.7, 1.0), (5.3, 1.0), (5.3, 5.6)], closed=True, width=1.3)
    c.segment((1.7, 2.9), (5.3, 2.9), color=FIRST, width=0.9)
    liquid = ("ABBABA", "BAABAB", "ABABBA")
    for j, r in enumerate(liquid):
        for i, s in enumerate(r):
            ball(c, (2.07 + 0.58 * i, 1.32 + 0.56 * j), FIRST if s == "A" else SECOND, 0.22)
    for s, p in (("B", (2.2, 3.6)), ("B", (3.2, 4.2)), ("A", (4.4, 3.7)), ("B", (4.6, 4.9)), ("A", (2.4, 4.9)), ("B", (3.6, 5.1))):
        ball(c, p, FIRST if s == "A" else SECOND, 0.22)
    c.segment((3.5, 5.6), (3.5, 6.2), width=1.3)
    c.circle((3.5, 6.65), 0.45, fill="white", width=1.2)
    c.arrow((3.5, 6.65), (3.75, 6.92), width=1.0)
    c.text((4.1, 6.7), "gauge: the total pressure $p$", pos="right")
    c.text((0.7, 0.25), "bath of steady temperature", pos="right")
    b1 = box(c, 10.9, 4.6, 3.6, 1.1, (r"a drop of the vapour:", "composition $y$"), SECOND)
    b2 = box(c, 10.9, 1.9, 3.6, 1.1, (r"a drop of the liquid:", "composition $x$"), FIRST)
    for y, b in ((4.6, b1), (1.9, b2)):
        c.arrow((5.35, y), (b[0] - b[2] / 2 - 0.05, b[1]), width=1.1)
