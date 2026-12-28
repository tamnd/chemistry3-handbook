"""B3, Chapter 9, fig:rbs-summary. Four frames: three places, a heart of RNA, two chances, four bonds."""

from _b3 import EDGE, GREY, PROTEIN, RNA, page, tint
from _b3_01 import lines, panel, words
from _b3_09 import ONE, RIGHTS, THREE, TWO, WRONGS, place, small
from chb.figlib import FULL, figure


@figure("b3-09-summary-ribosome", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four frames. Three places: a small ribosome with E, P and A. A heart of RNA: a purple disc with green spots only at its rim. Two chances: two doors with a GTP between them. Four bonds: four discs with a P for one amino acid.")
def summary(c):
    page(c, FULL, 2.6)
    text = (("three places", "a chain that jumps", "onto the new one"), ("a heart of RNA", "it holds two ends", "side by side"), ("two chances", "one weak test,", "used twice"), ("four bonds", "the price of one", "amino acid"))
    for j, (title, *rows) in enumerate(text):
        x0 = 0.06 + 3.37 * j
        panel(c, x0, 0.15, x0 + 3.25, 6.45, GREY, 0.97)
        words(c, x0 + 1.62, 6.0, title)
        lines(c, x0 + 1.62, 1.1, rows)
    x = 1.68
    small(c, x, 2.75, 0.55, {"E": THREE, "P": ONE, "A": TWO}, (THREE, ONE, TWO), -1, [("P", [ONE, GREY, GREY]), ("A", [TWO])])
    for u in "EPA":
        words(c, place(x, u, 0.55), 1.85, u, colour="mutedtext")
    x, y = 5.05, 3.65
    c.circle((x, y), 1.45, fill=tint(RNA, 0.72), color=RNA, width=1.2)
    for a, b in ((1.3, 0.5), (-1.2, 0.75), (0.45, 1.35), (-0.6, -1.3), (0.95, -1.05), (-1.4, -0.35)):
        c.circle((x + a, y + b), 0.24, fill=tint(PROTEIN, 0.4), color=PROTEIN, width=0.9)
    for d, ink in ((-0.17, ONE), (0.17, TWO)):
        c.circle((x + d, y), 0.15, fill=ink, color="white", width=0.8)
    x0, y = 6.8, 3.9
    for d, n in ((0.95, "1"), (2.3, "2")):
        c.path([(x0 + d - 0.22, y - 0.65), (x0 + d - 0.22, y + 0.65), (x0 + d + 0.22, y + 0.65), (x0 + d + 0.22, y - 0.65)], color=EDGE, width=2.0)
        words(c, x0 + d, y + 0.98, n)
        c.arrow((x0 + d, y - 0.8), (x0 + d, y - 1.6), color=WRONGS, width=2.4)
    for a, b in ((0.12, 0.66), (2.6, 3.14)):
        c.arrow((x0 + a, y), (x0 + b, y), color=RIGHTS, width=1.6)
    c.rounded_rect(x0 + 1.24, y - 0.24, x0 + 2.01, y + 0.24, 0.06, fill=tint("#B45309", 0.85), color="#B45309", width=1.0)
    words(c, x0 + 1.625, y, "GTP", colour="#B45309")
    x0 = 10.17
    for k, (n, name) in enumerate(((2, "loading"), (1, "the test"), (0, "the bond"), (1, "the shift"))):
        v = 5.1 - 0.72 * k
        words(c, x0 + 0.2, v, name, "right")
        for i in range(n):
            c.circle((x0 + 2.35 + 0.52 * i, v), 0.21, fill="#FCD34D", color="#A16207", width=1.0)
            words(c, x0 + 2.35 + 0.52 * i, v, "P")
        if n == 0:
            words(c, x0 + 2.35, v, "0")
