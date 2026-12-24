"""B1, Chapter 12, fig:dna-grooves. The fourth pair of 1BNA seen along the axis, with the short way and the long way from one sugar to the other."""

import math

import numpy as np
from _b1 import DNA, page
from _b1_12 import GREY, HOT, SECOND, WET, frame, places, plate, polar, say
from chb.figlib import FULL, figure

H, S, PAIR = 3.1, 0.31, 6


@figure("b1-12-grooves-from-above", size=(FULL, H), kind="molecule-3d",
        alt="A circle with a small cross in the middle, the axis. A pair of flat bases, A and T, lies across it. The two bonds to the sugars end at two dots that both lie below the axis. A short arc below joins the directions of the two dots, with the words short way, narrow groove. A long arc above joins them the other way, with the words long way, wide groove.")
def f(c):
    page(c, FULL, H)
    p = places()
    a, b = (p[s, n, "C1'"][:2] for s, n in (("A", PAIR), ("B", 25 - PAIR)))
    v = b - a
    t = -math.atan2(v[1], v[0])                             # the pair lies level, strand 1 at the left
    turn = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    a, b = turn @ a, turn @ b
    up = 1.0
    if (a[1] + b[1]) > 0:                                   # look from the other end, so that the short way is below
        up, a, b = -1.0, a * (1, -1), b * (1, -1)
    o = np.array([6.73, 4.1])
    assert abs(a[1] - b[1]) < 0.01 and up
    mid = o + S * (a + b) / 2
    place = lambda s: frame((mid[0], mid[1] + 2.48 * S), S, s)
    plate(c, "A", place(False), DNA, marks=False)
    plate(c, "T", place(True), SECOND, 0.7, marks=False)
    c.circle(o, 9.24 * S, color="light", width=1.0)
    for d in ((0.18, 0), (0, 0.18)):
        c.segment(o - d, o + d, color=HOT, width=1.4)
    say(c, o[0], o[1] + 0.42, "axis", HOT)
    one, two = (math.degrees(math.atan2(q[1], q[0])) % 360 for q in (a, b))
    r = 9.24 * S
    c.path([o + polar(u, r) for u in np.linspace(one, two, 40)], color=HOT, width=3.2)
    c.path([o + polar(u, r) for u in np.linspace(two, one + 360, 80)], color=WET, width=3.2)
    for q, u, ink in ((a, one, DNA), (b, two, SECOND)):
        c.circle(o + S * q, 0.09, color=None, fill="ink")
        c.segment(o + S * q, o + polar(u, r), color=GREY, width=0.8, dash="dashed")
        c.circle(o + polar(u, r), 0.13, color="white", width=0.8, fill=ink)
    say(c, o[0], o[1] - r - 0.4, "short way: narrow groove", HOT)
    say(c, o[0], o[1] + r + 0.35, "long way: wide groove", WET)
    say(c, 0.3, 2.35, "the dots: sugars", GREY, "right")
    say(c, 0.3, 1.8, "the circle: phosphorus", GREY, "right")
    say(c, 10.0, 2.35, f"short way: {two - one:.0f}°", HOT, "right")
    say(c, 10.0, 1.8, f"long way: {360 - two + one:.0f}°", WET, "right")
