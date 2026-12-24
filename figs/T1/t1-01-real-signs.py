"""T1, Chapter 1. Five signs of real drawings, and the boxes of this book for them."""

import math

from _t1 import MASS, page, words
from _t1_flowsheet import Sheet

from chb.figlib import WIDE, figure

H = 2.3


@figure("t1-01-real-signs", size=(WIDE, H), kind="drawing",
        alt="Five signs in a row, each with a box under it. A circle with a triangle is a pump: move. Two triangles that touch are a valve: let through. A circle with a zigzag line is a heat exchanger: warm. A tall narrow vessel with lines across is a column: part. A wide vessel is a tank: keep.")
def way(c):
    page(c, WIDE, H)
    w = 2.54 * WIDE
    y = 3.9
    for k, (name, verb) in enumerate((("pump", "move"), ("valve", "let through"), ("exchanger", "warm"), ("column", "part"),
                                      ("tank", "keep"))):
        x = w * (k + 0.5) / 5
        words(c, x, 5.5, name)
        s = Sheet(c)
        s.unit("b", x, 1.2, verb, w=1.9, h=0.85, colour=MASS)
        c.arrow((x, 2.6), (x, 1.85), color="muted")
        if k == 0:
            c.circle((x, y), 0.5, width=1.1)
            a = [math.radians(t) for t in (0, 125, 235)]
            c.path([(x + 0.5 * math.cos(t), y + 0.5 * math.sin(t)) for t in a], closed=True, width=1.1)
        elif k == 1:
            c.path([(x - 0.6, y - 0.35), (x - 0.6, y + 0.35), (x + 0.6, y - 0.35), (x + 0.6, y + 0.35)], closed=True, width=1.1)
        elif k == 2:
            c.circle((x, y), 0.5, width=1.1)
            c.path([(x - 0.85, y), (x - 0.3, y), (x - 0.12, y + 0.28), (x + 0.12, y - 0.28), (x + 0.3, y), (x + 0.85, y)], width=1.1)
        elif k == 3:
            c.rounded_rect(x - 0.3, y - 1.0, x + 0.3, y + 1.0, 0.28, width=1.1)
            for d in (-0.5, -0.25, 0.0, 0.25, 0.5):
                c.segment((x - 0.3, y + d), (x + 0.3, y + d), width=0.7, dash="dashed")
        else:
            c.rounded_rect(x - 0.75, y - 0.5, x + 0.75, y + 0.5, 0.3, width=1.1)
