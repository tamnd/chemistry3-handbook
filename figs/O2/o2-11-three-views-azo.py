"""O2, Chapter 11, fig:dzn-three-views. An orange cloth, one molecule of the dye 4-(phenylazo)phenol between two threads, and its skeleton with the row."""

import math

import numpy as np
from _o2 import page
from _o2_11 import GREY, ORANGE, at_angle, bridge, group, heading, line, row, say, sides, tint

from chb.figlib import FULL, elements, figure

H = 2.35
BALL = {"C": 0.17, "N": 0.17, "O": 0.17, "H": 0.11}


def thread(c, y0, bow, wide=0.62):
    """A piece of a thread from left to right, with the lines of its fibres."""
    xs = np.linspace(4.75, 8.75, 40)
    mid = lambda x: y0 + bow * math.sin((x - 4.75) / 4.0 * math.pi)
    c.polygon([(x, mid(x) + wide / 2) for x in xs] + [(x, mid(x) - wide / 2) for x in xs[::-1]], color=GREY, width=0.8, fill="#F1ECE2")
    for s in (-0.16, 0.0, 0.16):
        c.curve([(x, mid(x) + s) for x in xs], color=tint(GREY, 0.55), width=0.6)


@figure("o2-11-three-views-azo", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three pictures side by side. Left: a piece of woven orange cloth. Middle: a molecule of balls between two threads, two rings of carbon atoms with two nitrogen atoms between them and an oxygen atom at one end. "
            "Right: the skeleton of the same molecule, two rings with N=N between them and OH at one end. An orange line goes around both rings, the bridge and the oxygen atom.")
def views(c):
    page(c, FULL, H)
    for x, words in ((2.0, "the cloth"), (6.75, "one molecule"), (11.2, "its skeleton")):
        heading(c, x, 0.35, words)
    for i in range(8):
        for j in range(8):
            x, y, over = 0.5 + 0.385 * i, 1.3 + 0.5 * j, (i + j) % 2
            w, h = (0.37, 0.4) if over else (0.31, 0.49)
            c.rounded_rect(x + 0.19 - w / 2, y + 0.24 - h / 2, x + 0.19 + w / 2, y + 0.24 + h / 2, 0.08, color="#B9560A", width=0.6, fill=ORANGE if over else tint(ORANGE, 0.22))
    thread(c, 4.85, 0.25)
    thread(c, 1.5, -0.2)
    b = 0.42
    r, s, n, m = bridge(c, 5.62, 2.75, b)
    o = s.out(2)
    atoms = [("C", r[k]) for k in range(1, 7)] + [("C", s[k]) for k in range(1, 7)] + [("N", n), ("N", m), ("O", o), ("H", o + 0.3 * at_angle(-30))]
    atoms += [("H", r.out(k, 0.75)) for k in (1, 3, 4, 5, 6)] + [("H", s.out(k, 0.75)) for k in (1, 3, 4, 6)]
    line(c, s[2], o, o + 0.3 * at_angle(-30))
    for ring in (r, s):
        for k in range(1, 7):
            line(c, ring[k], ring.out(k, 0.6))
    for symbol, p in sorted(atoms, key=lambda a: a[0] == "H"):
        elements.atom(c, p, symbol, BALL[symbol], show="none")
    r, s, n, m = bridge(c, 10.05, 2.6, 0.5)
    o = s.out(2)
    line(c, s[2], s.out(2, 0.68))
    group(c, o, "OH")
    row(c, sides(r) + sides(s) + [(r[2], n), (n, m), (m, s[5]), (s[2], o - 0.1 * s.unit(2))], fills=(r, s), r=0.22)
    say(c, 11.2, 5.3, "the line goes around the part", GREY)
    say(c, 11.2, 4.88, "that takes the light", GREY)
