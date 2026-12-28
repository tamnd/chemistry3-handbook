"""M2, Chapter 3: layers from above. The square and the packed layer, the two kinds of hollows, and the choice of the third layer."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_03 import (
    BALL,
    FIRST,
    GREY,
    INK,
    SECOND,
    STEP,
    WRONG,
    cross,
    globe,
    hook,
    page,
    shift,
    words,
)
from chb.figlib import FULL, figure, tint

R3 = math.sqrt(3)
PALE = tint(FIRST, 0.62)


def coins(c, at, d, points, colour, r=0.5, width=0.7, layer=2):
    for p in points:
        c.circle(tuple(np.array(at) + d * np.asarray(p)), r * d, n=60, fill=colour, color="ink", width=width, layer=layer)


@figure("m2-03-square-and-hexagon", size=(FULL, 2.75), kind="drawing",
        alt="Two layers of equal circles from above. Left four rows of four in squares, with one square drawn that holds one circle, and the number 0.785. Right the rows are "
            "shifted into each other, with a rhombus that holds four parts of circles, and the number 0.907.")
def two_layers(c):
    page(c, FULL, 2.75)
    d = 1.22
    a, b = np.array([1.4, 1.95]), np.array([7.6, 1.95])
    coins(c, a, d, [(i, j) for i in range(4) for j in range(4)], PALE)
    c.path([tuple(a + d * np.array(p)) for p in ((0.5, 0.5), (1.5, 0.5), (1.5, 1.5), (0.5, 1.5))], closed=True, color=WRONG, width=1.8)
    rows = [(i + 0.5 * (j % 2), j * R3 / 2) for j in range(4) for i in range(4)]
    coins(c, b, d, rows, PALE)
    c.path([tuple(b + d * np.array(p)) for p in ((1, 0), (2, 0), (2.5, R3 / 2), (1.5, R3 / 2))], closed=True, color=WRONG, width=1.8)
    for x, name, share in ((a[0] + 1.5 * d, "in squares", 0.785), (b[0] + 1.75 * d, "shifted, a packed layer", 0.907)):
        words(c, x, 0.85, name)
        words(c, x, 0.35, f"{share:.3f} is filled", colour="mutedtext")
    assert abs(math.pi / 4 - 0.785) < 5e-4 and abs(math.pi / 2 / R3 - 0.907) < 5e-4


@figure("m2-03-check-how-full", size=(FULL, 2.55), kind="drawing",
        alt="Two layers of equal circles, named P and Q. In both each second row is shifted by half a circle. In P the rows lie one full diameter apart and there are gaps "
            "between them. In Q the rows lie closer and sink into each other.")
def how_full(c):
    page(c, FULL, 2.55)
    d = 1.22
    for x, y, up, name in ((1.2, 1.35, 1.0, "P"), (7.7, 1.55, R3 / 2, "Q")):
        coins(c, (x, y), d, [(i + 0.5 * (j % 2), j * up) for j in range(4) for i in range(4)], tint(SECOND, 0.62))
        words(c, x + 1.75 * d, 0.32, f"layer {name}")


def names(c, at, d, points, text, colour="ink", size=""):
    for p in points:
        x = np.array(at) + d * np.asarray(p)
        c.text(tuple(x), text, pos="center", color=colour, size=size)


@figure("m2-03-places-b-and-c", size=(FULL, 2.85), kind="drawing",
        alt="Left a packed layer of circles with the letter A in each. The hollows between them have the letters B and C in turn, so that around each circle six hollows read B, C, B, C, "
            "B, C. Right a ball in a hollow B and another in the neighbouring hollow C: they overlap, and a cross stands beside them.")
def places(c):
    page(c, FULL, 2.85)
    d, at = 1.62, np.array([1.0, 1.35])
    grid = [(i + 0.5 * j, j * R3 / 2) for j in range(4) for i in range(-(j // 2), 4 - (j // 2))]
    coins(c, at, d, grid, BALL["A"])
    names(c, at, d, grid, "A", size="")
    near = [np.array(p) for p in grid]
    for k in "BC":
        for i in range(-3, 6):
            for j in range(-1, 5):
                p = shift(k) + np.array([i + 0.5 * j, j * R3 / 2])
                if sum(np.linalg.norm(p - q) < 0.6 for q in near) == 3:
                    x = tuple(at + d * p)
                    c.circle(x, 0.2, n=30, fill="#FFFFFF", color=INK[k], width=1.1)
                    c.text(x, k, pos="center", color=INK[k], size="small")
    d, at = 1.62, np.array([9.65, 2.2])
    grid = [(0, 0), (1, 0), (0.5, R3 / 2), (1.5, R3 / 2)]
    coins(c, at, d, grid, BALL["A"])
    for k, p in (("B", shift("B")), ("C", np.array([1.0, 2 * STEP]))):
        x = tuple(at + d * p)
        c.circle(x, 0.5 * d, n=60, color=INK[k], width=2.0, fill=BALL[k], opacity=0.55)
        c.text(x, k, pos="center", color=INK[k])
    cross(c, 10.9, 1.02, 0.17)
    words(c, 10.9, 0.45, "two neighbouring hollows overlap", size="small")


@figure("m2-03-third-layer-has-a-choice", size=(FULL, 3.2), kind="crystal",
        alt="Two piles of three layers. Each one is drawn from the side with small balls, and below that from above with balls that touch. Left the top layer lies straight over the lowest layer, and the letters read A, B, A. "
            "Right the top layer lies over free hollows, and the letters read A, B, C.")
def choice(c):
    page(c, FULL, 3.2)
    d = 0.95
    for x0, word, say in ((0.7, "ABA", "over the first layer"), (7.4, "ABC", "over the free hollows")):
        at = np.array([x0 + 0.3, 1.5])
        low = [np.array([i + 0.5 * (j % 2), j * R3 / 2]) for j in range(4) for i in range(5)]
        b0 = shift("B") + np.array([1.5, R3 / 2])
        mid = [b0] + [b0 + np.array([math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))]) for k in range(6)]
        hollows = [b0 + 2 * STEP * np.array([math.cos(math.radians(30 + 60 * k)), math.sin(math.radians(30 + 60 * k))]) for k in range(6)]
        over = [min(np.linalg.norm(p - q) for q in low) < 1e-6 for p in hollows]
        assert sum(over) == 3                                     # three hollows of B lie over a ball of A, and three over a free hollow
        top = [p for p, o in zip(hollows, over, strict=True) if o == (word == "ABA")]
        layers = [("A", low), ("B", mid), (word[2], top)]
        for k, (t, pts) in enumerate(layers):
            above = [q for _, more in layers[k + 1:] for q in more]
            for p in pts:
                globe(c, at + d * p, 0.5 * d, BALL[t], spot=False)
                if all(np.linalg.norm(p - q) > 0.66 for q in above):
                    c.text(tuple(at + d * p), t, pos="center", color="ink", size="small")
        words(c, x0 + 2.4, 0.67, " ".join(word))
        words(c, x0 + 2.4, 0.25, f"the third layer lies {say}", colour="mutedtext", size="small")
        y, w = 5.65, d * R3 / 2
        for k, t in enumerate(word):
            for i in range(4 - k):
                globe(c, (x0 + 1.2 + w * (i + "ABC".index(t) / 3), y + k * d * 0.816), 0.27 * d, BALL[t], spot=False)
            words(c, x0 + 0.4, y + k * d * 0.816, t, colour=INK[t])
        words(c, x0 + 4.75, y + 0.78, ["from", "the side"], colour="mutedtext", size="small")


@figure("m2-03-error-one-third-layer", size=(FULL, 2.1), kind="drawing",
        alt="Three fields from above. The first, with a cross, shows only the second layer with its hollows, all alike, and the words one place. The second, with a hook, shows a "
            "hollow that lies over a ball of the first layer. The third, with a hook, shows a hollow that lies over a free hollow of the first layer.")
def error(c):
    page(c, FULL, 2.1)
    d = 1.0
    B0 = [shift("B") + np.array(p) for p in ((0, 0), (1, 0), (0.5, R3 / 2), (1.5, R3 / 2), (-0.5, R3 / 2), (0, R3), (1, R3))]
    A0 = [np.array(p) for p in ((0, 0), (1, 0), (2, 0), (0.5, R3 / 2), (1.5, R3 / 2), (-0.5, R3 / 2), (0, R3), (1, R3), (2, R3), (2.5, R3 / 2), (0.5, 3 * R3 / 2), (1.5, 3 * R3 / 2))]
    for n, x0 in enumerate((1.2, 5.75, 10.3)):
        at = np.array([x0, 1.6])
        if n:
            coins(c, at, d, A0[:9], BALL["A"], width=0.5)
        for p in B0:
            c.circle(tuple(at + d * p), 0.5 * d, n=60, color="ink" if not n else INK["B"], width=0.8 if not n else 1.6, fill=BALL["B"], opacity=1.0 if not n else 0.45)
        spots = {0: [], 1: [np.array([0.5, R3 / 2])], 2: [shift("C")]}[n]
        if n == 0:
            for p in (np.array([0.5, R3 / 2]), shift("C")):
                c.circle(tuple(at + d * p), 0.13, n=24, fill="#FFFFFF", color="ink", width=1.0)
        else:
            t = "AC"[n - 1]
            for p in spots:
                c.circle(tuple(at + d * p), 0.24, n=30, fill="#FFFFFF", color=INK[t], width=1.8)
                c.text(tuple(at + d * p), t, pos="center", color=INK[t])
        y = 0.75
        (cross if n == 0 else hook)(c, x0 - 0.75, y, 0.15)
        words(c, x0 + 0.95, y, ("all hollows look alike", "over a ball: A B A", "over a hollow: A B C")[n], size="small")
        words(c, x0 + 0.95, y - 0.42, ("only the top layer is seen", "through to the first layer", "through to the first layer")[n], size="small", colour="mutedtext")


@figure("m2-03-problem-layer-of-coins", size=(FULL, 1.95), kind="drawing",
        alt="A packed layer of large circles in three rows. In each gap between three of them sits a small circle that touches all three. Beside it one gap is drawn larger, with the "
            "radius R of a large circle and r of the small one, and the triangle through the three middles.")
def small_coins(c):
    page(c, FULL, 1.95)
    d, at, q = 1.45, np.array([1.0, 1.2]), 2 / R3 - 1
    grid = [np.array([i + 0.5 * (j % 2), j * R3 / 2]) for j in range(3) for i in range(4)]
    coins(c, at, d, grid, tint(FIRST, 0.62))
    for i in range(-1, 5):
        for j in range(3):
            for p in (np.array([i + 0.5 * (j % 2) + 0.5, j * R3 / 2 + STEP]), np.array([i + 0.5 * (j % 2) + 0.5, j * R3 / 2 - STEP])):
                if sum(np.linalg.norm(p - g) < 0.6 for g in grid) == 3:
                    c.circle(tuple(at + d * p), 0.5 * d * q, n=40, fill=SECOND, color="ink", width=0.7)
    d, at = 2.5, np.array([9.4, 1.55])
    tri = [np.array(p) for p in ((0, 0), (1, 0), (0.5, R3 / 2))]
    for p, (u, v) in zip(tri, ((0, 60), (120, 180), (240, 300)), strict=True):
        m = at + d * p
        c.path([tuple(m)] + [tuple(m + 0.5 * d * np.array([math.cos(math.radians(w)), math.sin(math.radians(w))])) for w in np.linspace(u, v, 25)], closed=True,
               fill=tint(FIRST, 0.62), color="ink", width=0.8)
    c.path([tuple(at + d * p) for p in tri], closed=True, color=GREY, width=1.0)
    m = at + d * shift("B")
    c.circle(tuple(m), 0.5 * d * q, n=60, fill=SECOND, color="ink", width=0.9)
    c.segment(tuple(at), tuple(m), color=WRONG, width=1.3)
    c.label(tuple(at + 0.27 * d * np.array([math.cos(math.radians(30)), math.sin(math.radians(30))]) + (-0.13, 0.24)), "R", pos="center")
    c.label((m[0] + 0.42, m[1] + 0.05), "r", pos="center")
    assert abs(np.linalg.norm(shift("B")) - 0.5 * (1 + q)) < 1e-9
