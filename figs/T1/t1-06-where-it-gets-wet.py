"""T1, Chapter 6, Section 5. Four walls that are colder than the dew point of the air beside them."""

import math

from _t1 import page
from _t1_06 import GREY, METAL, PALE, WATER, drop, panel, rect, tint, words

from chb.figlib import FULL, figure

H = 2.9
NAMES = (("a window", "in winter"), ("a cold pipe", "in summer"), ("spectacles", "in a warm room"), ("a bridge", "in the morning"))


@figure("t1-06-where-it-gets-wet", size=(FULL, H), kind="drawing",
        alt="Four pictures. A window with drops on its lower half. A pipe with cold water, with drops that hang from it and fall. A pair of spectacles with white mist on the glasses. A bridge over a river, with a wet road on the bridge and a dry one beside it.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate(NAMES):
        x = 0.15 + 3.32 * k
        panel(c, x, 0.2, x + 3.2, 7.1)
        words(c, x + 1.6, 1.05, list(name))
    x = 0.15
    rect(c, x + 0.6, 2.4, x + 2.6, 6.4, width=3.0, colour="#8A6D3B", fill="white")
    rect(c, x + 0.68, 2.5, x + 2.52, 4.1, colour=None, fill=PALE)
    c.segment((x + 1.6, 2.4), (x + 1.6, 6.4), color="#8A6D3B", width=2.4)
    for i in range(12):
        drop(c, x + 0.86 + 0.5 * (i % 4) + (0.05 if i % 4 < 2 else 0.12), 2.75 + 0.42 * (i // 4) + 0.12 * (i % 2), 0.07, run=i % 3 == 0)
    x += 3.32
    rect(c, x + 0.15, 4.6, x + 3.05, 5.3, width=1.3, fill=tint(METAL, 0.45))
    c.path([(x + 0.6, 4.95), (x + 2.5, 4.95)], color=WATER, width=1.6, arrow="->")
    for i in range(8):
        drop(c, x + 0.35 + 0.36 * i, 4.44, 0.08)
    for u, v in ((0.9, 3.6), (1.9, 3.1), (2.4, 3.8)):
        drop(c, x + u, v, 0.1)
    x += 3.32
    for u in (0.85, 2.35):
        c.circle((x + u, 4.5), 0.62, width=2.0, fill=tint(GREY, 0.72))
        for i in range(9):
            a, r = 2.4 * i, 0.15 + 0.045 * i
            c.circle((x + u + r * math.cos(a), 4.5 + r * math.sin(a)), 0.05, color="white", width=0.5, fill="white")
    c.arc((x + 1.6, 4.45), 0.24, 20, 160, width=2.0)
    c.path([(x + 0.25, 4.65), (x + 0.12, 5.3)], width=1.8)
    c.path([(x + 2.95, 4.65), (x + 3.08, 5.3)], width=1.8)
    x += 3.32
    rect(c, x + 0.1, 2.1, x + 3.1, 2.75, colour=None, fill=PALE)
    for u in (0.1, 2.5):
        rect(c, x + u, 2.1, x + u + 0.6, 4.2, colour="#6B3F1D", fill=tint("#6B3F1D", 0.6))
    rect(c, x + 0.7, 3.95, x + 2.5, 4.2, width=1.1, fill=tint(METAL, 0.3))
    c.segment((x + 0.7, 4.27), (x + 2.5, 4.27), color=WATER, width=3.0)
    for i in range(5):
        drop(c, x + 0.86 + 0.37 * i, 4.5, 0.075)
    for u in (0.7, 1.3, 1.9, 2.5):
        c.segment((x + u, 4.2), (x + u, 5.2), width=1.0)
    c.segment((x + 0.7, 5.2), (x + 2.5, 5.2), width=1.2)
    for u, v in ((1.15, 3.6), (2.05, 3.6)):
        c.path([(x + u, v - 0.6), (x + u, v + 0.2)], color=GREY, width=0.9, arrow="<-")
        c.path([(x + u, 5.4), (x + u, 6.2)], color=GREY, width=0.9, arrow="->")
