"""S1, Chapter 8, fig:bnd-what-machines-do. A press, a pipe bender, a rope machine and a wire machine."""

import math

import numpy as np
from _s1 import INK, Art, box, dense, number, oval, page, tube
from _s1_08 import arrow

from chb.figlib import FULL, figure

COLOURS = "real"
STEEL, EDGE, BODY, CARTON, CARTON_LINE = "#BFC8D2", "#46505C", "#5E87B8", "#D9B77E", "#7A5B32"


def press(a):
    a.shape(box(-1.75, 0.0, 1.75, 0.3, 0.05), BODY)
    for x in (-1.75, 1.45):
        a.shape(box(x, 0.0, x + 0.3, 3.1, 0.05), BODY)
    a.shape(box(-1.75, 2.8, 1.75, 3.15, 0.05), BODY)
    a.shape(box(-0.16, 1.7, 0.16, 2.85, 0.03), STEEL, EDGE)
    for k in range(5):                                       # flat boxes in layers
        y = 0.3 + 0.21 * k
        a.shape(box(-1.3, y, 1.3, y + 0.21, 0.04), CARTON, CARTON_LINE, 1.0)
        for x in np.arange(-1.2 + 0.1 * (k % 2), 1.1, 0.3):
            a.stroke([(x, y + 0.03), (x + 0.12, y + 0.17)], CARTON_LINE, 0.7, soft=False)
    a.shape(box(-1.38, 1.36, 1.38, 1.68, 0.05), STEEL, EDGE)
    arrow(a, [(0.75, 2.65), (0.75, 1.8)])


def bender(a):
    a.shape(oval((0.2, 1.5), 0.95, 0.95), BODY)
    a.dot((0.2, 1.5), 0.16, STEEL, EDGE)
    t = np.radians(np.linspace(-90, 25, 18))
    bow = [(0.2 + 1.17 * math.cos(q), 1.5 + 1.17 * math.sin(q)) for q in t]
    end = (bow[-1][0] - 1.35 * math.sin(t[-1]), bow[-1][1] + 1.35 * math.cos(t[-1]))
    line = np.array([*dense([(-2.5, 0.33), (0.0, 0.33)], 0.2, closed=False), *bow, *dense([bow[-1], end], 0.2, closed=False)[1:]])
    a.shape(tube(line, 0.42, soft=False), STEEL, EDGE, 1.3)
    a.stroke(line[1:-1] + (0, 0.05), "#FFFFFF", 2.2, soft=False)
    a.shape(box(-2.2, -0.12, -0.9, 0.12, 0.05), BODY)
    a.dot((1.95, 1.55), 0.36, BODY, INK, 1.2)
    a.dot((1.95, 1.55), 0.1, STEEL, EDGE)
    arrow(a, [(1.6, 0.25), (2.35, 0.75), (2.62, 1.6)])


def rope(a):
    a.shape(oval((-2.35, 1.5), 0.5, 1.2), BODY)
    knot, x = (-0.55, 1.5), np.linspace(-0.62, 2.75, 140)
    for y, col in ((2.3, "#E3C489"), (1.5, "#CFA35E"), (0.7, "#E3C489")):
        a.shape(tube([(-2.35, y), knot], 0.2, 0.2), col, "#7A5B32", 1.1)
        a.dot((-2.35, y), 0.14, STEEL, EDGE, 1.0)
    f = 0.24 + 0.05 * np.abs(np.sin(x * 5.2))
    a.shape(np.array([*zip(x, 1.5 + f, strict=True), *zip(x[::-1], 1.5 - f[::-1], strict=True)]), "#D9B271", "#7A5B32", 1.3)
    for q in np.arange(-0.4, 2.6, 0.302):
        a.stroke([(q - 0.12, 1.24), (q, 1.42), (q + 0.06, 1.58), (q + 0.18, 1.76)], "#7A5B32", 1.3)
    arrow(a, [(0.75, 2.05), (1.15, 2.5), (1.6, 2.35), (1.75, 1.95)])


def wire(a):
    a.shape(tube([(-2.65, 1.5), (-0.4, 1.5)], 0.62, soft=False), "#D9905B", "#7C421C", 1.3)
    a.stroke([(-2.5, 1.64), (-0.6, 1.64)], "#FFFFFF", 2.0, soft=False)
    a.stroke([(0.3, 1.5), (1.8, 1.5)], "#7C421C", 5.4, soft=False)
    a.stroke([(0.3, 1.5), (1.8, 1.5)], "#D9905B", 3.4, soft=False)
    a.shape(np.array([(-0.65, 0.5), (0.35, 0.5), (0.35, 2.5), (-0.65, 2.5)]), STEEL, EDGE, 1.3)
    a.shape(np.array([(-0.65, 1.83), (-0.65, 1.17), (0.35, 1.42), (0.35, 1.58)]), "#D9905B", "#7C421C", 1.1)
    a.dot((2.1, 0.92), 0.72, BODY, INK, 1.2)
    for r in (0.62, 0.5, 0.38):
        a.shape(oval((2.1, 0.92), r, r), "none", "#D9905B", 2.4)
    a.stroke([(1.8, 1.5), (2.1, 1.56)], "#D9905B", 3.4, soft=False)
    a.dot((2.1, 0.92), 0.14, STEEL, EDGE)
    arrow(a, [(0.6, 2.05), (1.9, 2.05)])


@figure("s1-08-what-machines-do", size=(FULL, 3.1), kind="drawing",
        alt="Four pictures with numbers. One: a press pushes a plate down on a pile of old boxes. Two: a machine bends a metal pipe round a wheel. Three: three threads come together and are twisted "
            "into a rope. Four: a thick bar of metal goes into a block with a hole, and a long thin wire comes out and goes round a wheel.")
def machines(c):
    page(c, FULL, 3.1)
    for k, f in enumerate((press, bender, rope, wire)):
        x, y = 0.05 + 6.76 * (k % 2), 3.96 * (1 - k // 2)
        Art(c).shape(box(x, y + 0.05, x + 6.6, y + 3.8, 0.3), "#EEF3F8", "#C9B99C", 1.0)
        f(Art(c, (x + 3.45, y + (0.36 if k else 0.3)), 0.98))
        number(c, (x + 0.5, y + 3.3), k + 1)
