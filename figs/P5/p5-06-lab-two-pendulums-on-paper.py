"""P5, Chapter 6, fig:nmd-lab-sheet. The sheet of the paper lab with its two strips and the first points."""

import math

from _p5 import SHAKE, page

from chb.figlib import figure

SIDE = 0.28


def pair(n):
    a, b = math.cos(2 * math.pi * 10 * n / 42), math.cos(2 * math.pi * 11 * n / 42)
    return a + b, a - b


@figure("p5-06-lab-two-pendulums-on-paper", size=(5.3, 2.75), kind="drawing",
        alt="Two strips of squared paper, 42 squares long and four units high, one above the other. The upper one is called first bond, A plus B, the lower one second bond, A minus B. On each strip the points of the squares 0 to 3 are drawn. The squares 21 and 42 are marked.")
def sheet(c):
    page(c, 5.3, 2.75)
    x0 = 1.25
    for name, words, mid, which in (("first bond", "$A+B$", 5.2, 0), ("second bond", "$A-B$", 2.0, 1)):
        for k in range(43):
            c.segment((x0 + SIDE * k, mid - 4 * SIDE), (x0 + SIDE * k, mid + 4 * SIDE), color="light", width=0.9 if k % 21 == 0 else 0.35)
        for k in range(-4, 5):
            c.segment((x0, mid + SIDE * k), (x0 + 42 * SIDE, mid + SIDE * k), color="light", width=0.35)
        c.segment((x0, mid), (x0 + 42 * SIDE, mid), width=0.8)
        for v in (-2, 0, 2):
            c.text((x0 - 0.1, mid + 2 * SIDE * v), r"\strut " + (str(v) if v >= 0 else "$-$2"), pos="left", size="small", gap=0)
        for n in range(4):
            c.circle((x0 + SIDE * n, mid + 2 * SIDE * pair(n)[which]), 0.075, color=SHAKE, width=0.5, fill=SHAKE, layer=3)
        c.text((x0 + 1.3, mid + 4 * SIDE + 0.24), rf"\strut {name}, {words}", pos="right", size="small", gap=0)
        for k in (0, 21, 42):
            c.text((x0 + SIDE * k, mid - 4 * SIDE - 0.05), rf"\strut {k}", pos="below", size="small", gap=0)
    c.text((x0 + SIDE * 10.5, 0.42), r"\strut you compute", pos="below", size="small", color="mutedtext", gap=0)
    c.text((x0 + SIDE * 31.5, 0.42), r"\strut you guess with a dashed line", pos="below", size="small", color="mutedtext", gap=0)
