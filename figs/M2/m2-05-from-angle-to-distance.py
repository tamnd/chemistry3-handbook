"""M2, Chapter 5, Section 5.2: Bragg's path, the distance for each angle, and the planes with a two in their name."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_05 import GOLD, MARK, RAY, RECORD, SALT, angle, page
from chb.figlib import FULL, WIDE, figure
from chb.figlib import physics as ph


@figure("m2-05-path-between-planes", size=(FULL, 2.5), kind="drawing",
        alt="Two rows of atoms at the distance d. Two rays come from the left and leave to the right at the same angle theta. The lower "
            "ray has a longer way, marked by two thick pieces, each d times the sine of theta long.")
def path(c):
    page(c, FULL, 2.5)
    t, d, y1 = math.radians(24), 2.0, 3.6
    for y in (y1, y1 - d):
        c.segment((1.2, y), (11.2, y), color="muted", width=0.5)
        for x in np.arange(1.7, 11.0, 1.5):
            c.circle((x, y), 0.2, fill="light", color="ink", width=0.6)
    a, b = np.array([6.2, y1]), np.array([6.2, y1 - d])
    i, o = np.array([math.cos(t), -math.sin(t)]), np.array([math.cos(t), math.sin(t)])
    long = 5.2
    for q in (a, b):
        c.arrow(q - long * i, q - 0.22 * i, color=SALT, width=0.9)
        c.arrow(q + 0.22 * o, q + long * o, color=SALT, width=0.9)
    p, r = b - d * math.sin(t) * i, b + d * math.sin(t) * o
    c.segment(p, b, color=MARK, width=3)
    c.segment(b, r, color=MARK, width=3)
    c.segment(a, p, color="ink", width=0.7, dash="dashed")
    c.segment(a, r, color="ink", width=0.7, dash="dashed")
    c.label((6.2, y1 - d - 0.25), r"\text{extra way } 2d\sin\theta", pos="below", gap=3, color=MARK)
    c.arrow((11.6, y1), (11.6, y1 - d), both=True, width=0.7)
    c.label((11.6, y1 - d / 2), "d", pos="right", gap=3)
    c.angle(a, a + (1, 0), a + o, r"\theta", r=21)
    c.angle(a, a - i, a - (1, 0), r"\theta", r=21)


@figure("m2-05-angle-against-distance", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A falling curve of the distance in pm against the angle from 15 to 90 degrees. Five dots of sodium chloride lie on it, from "
            "326 pm at 27.4 degrees to 163 pm at 56.5 degrees. The end of the curve at 180 degrees would be 77 pm.")
def curve(c):
    f = ph.Frame(c, (15, 90), (50, 600), box=(0, 0, 9.0, 5.2))
    f.axes(r"2\theta", "d", r"{}^\circ", "pm", xticks=range(20, 91, 10), yticks=range(100, 601, 100), over=0.2)
    f.curve(lambda x: RAY / (2 * math.sin(math.radians(x / 2))), 15, 90, color=MARK)
    for n, words in ((3, "111"), (4, "200"), (8, "220"), (11, "311"), (12, "222")):
        d = RECORD["NaCl"] / math.sqrt(n)
        c.point(f(angle(d), d), color=SALT, r=2.4)
        up = n in (4, 8, 12)
        c.label(f(angle(d), d), words, pos="above right" if up else "below left", gap=3, color=SALT, size="footnotesize")


@figure("m2-05-half-planes", size=(FULL, 2.2), panels=2, kind="drawing",
        alt="The same row of cells twice. On the left, planes one edge apart, and the way of the lower ray is two waves longer. On the "
            "right, planes half an edge apart, and the way is one wave longer. The angle is the same.")
def halves(a, b):
    t = math.asin(2 / 5.2)
    for c, step, words in ((a, 2.6, "distance $a$, two waves more"), (b, 1.3, "distance $a/2$, one wave more")):
        c.view(-3.4, 3.4, -3.5, 1.9)
        for x in (-3.0, 0.0, 3.0):
            c.segment((x, 0), (x, -2.6), color="muted", width=0.5)
        y = 0.0
        while y > -2.7:
            c.segment((-3.2, y), (3.2, y), color=MARK, width=1.4 if y in (0.0, -2.6) or step < 2 else 0.5)
            y -= step
        i, o = np.array([math.cos(t), -math.sin(t)]), np.array([math.cos(t), math.sin(t)])
        for q in ((0, 0), (0, -step)):
            q = np.array(q, float)
            c.segment(q - 3.2 * i, q, color=SALT, width=0.9)
            c.arrow(q, q + 3.2 * o, color=SALT, width=0.9)
        p, r = np.array([0, -step]) - step * math.sin(t) * i, np.array([0, -step]) + step * math.sin(t) * o
        c.segment((0, 0), p, color="ink", width=0.6, dash="dashed")
        c.segment((0, 0), r, color="ink", width=0.6, dash="dashed")
        for u, v in ((p, np.array([0, -step])), (np.array([0, -step]), r)):
            c.segment(u, v, color=GOLD, width=3)
        c.text((0, -3.2), words, pos="center")


@figure("m2-05-check-distance", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="The curve of the distance against the angle between 30 and 50 degrees, with a grid of 10 pm and 2 degrees. A dashed line "
            "goes up from 40 degrees to the curve.")
def check(c):
    f = ph.Frame(c, (30, 50), (180, 300), box=(0, 0, 9.0, 4.6))
    f.axes(r"2\theta", "d", r"{}^\circ", "pm", xticks=range(30, 51, 2), yticks=range(180, 301, 20), over=0.2)
    for y in range(190, 300, 20):
        c.path([f(30, y), f(50, y)], color="light", width=0.4)
    g = lambda x: RAY / (2 * math.sin(math.radians(x / 2)))
    f.curve(g, 30, 50, color=MARK)
    c.segment(f(40, 180), f(40, g(40)), color=SALT, width=0.9, dash="dashed")
    c.point(f(40, g(40)), color=SALT, r=2.4)
    c.text(f(40, g(40)), "a line at 40 degrees", pos="above right", gap=4, color=SALT)


assert round(RAY / (2 * math.sin(math.radians(20))), 1) == 225.2
