"""M2, Chapter 3: the two pictures with real colours, a pile of oranges and copper in three views."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_03 import FIRST, GREY, RISE, Cell, Space, globe, page, words
from chb.figlib import FULL, figure, tint

COLOURS = "real"
R3 = math.sqrt(3)
ORANGE, SHADE, COPPER = "#F08A1C", "#C9660A", "#C77B4E"


@figure("m2-03-opening-pile-of-oranges", size=(FULL, 3.35), kind="drawing",
        alt="A pile of oranges on a wooden board, seen from the front and a little from above. The lowest layer is a triangle with six oranges along each side, and the layers above have five, four, three, two and one. "
            "Each orange lies in the hollow between three of the layer below.")
def oranges(c):
    page(c, FULL, 3.35)
    c.path([(0.6, 0.75), (12.9, 0.75), (11.7, 2.55), (1.8, 2.55)], closed=True, fill="#D9B98A", color="#7A5A32", width=1.0)
    for t in (0.25, 0.5, 0.75):
        c.segment((0.6 + 1.2 * t, 0.75 + 1.8 * t), (12.9 - 1.2 * t, 0.75 + 1.8 * t), color="#B48F5C", width=0.6)
    c.path([(0.6, 0.75), (12.9, 0.75), (12.9, 0.45), (0.6, 0.45)], closed=True, fill="#B48F5C", color="#7A5A32", width=1.0)
    n, tilt = 6, math.radians(17)
    balls = []
    for k in range(n):
        m = n - k
        for i in range(m):
            for j in range(m - i):
                balls.append(np.array([i + j / 2 + k / 2, j * R3 / 2 + k * R3 / 6, k * RISE]))   # the lowest row in front, the corner behind
    assert len(balls) == n * (n + 1) * (n + 2) // 6
    eye = np.array([0, -math.cos(tilt), math.sin(tilt)])
    over = np.array([0, math.sin(tilt), math.cos(tilt)])
    d, r = 1.42, 0.71
    rng = np.random.default_rng(5)
    for p in sorted(balls, key=lambda p: float(p @ eye)):
        x = np.array([6.75 + d * (p[0] - (n - 1) / 2), 1.62 + d * float(p @ over)])
        c.circle(tuple(x), r, n=60, fill=SHADE, color="#7A3E05", width=0.7)
        for f, w in ((0.9, 0.35), (0.76, 0.75)):
            c.circle(tuple(x + r * (1 - f) * np.array([-0.55, 0.75])), r * f, n=48, fill=tint(ORANGE, 0.0 if f > 0.8 else 0.12), color=None, opacity=w)
        c.circle(tuple(x + r * np.array([-0.32, 0.42])), 0.17 * r, n=24, fill="#FFE3BC", color=None)
        t = rng.uniform(0, 2 * math.pi)
        s = x + r * 0.55 * np.array([math.cos(t), math.sin(t)])
        c.circle(tuple(s), 0.05, n=12, fill="#6B7A2A", color="#4A5518", width=0.4)


@figure("m2-03-three-views-copper", size=(FULL, 2.7), kind="three-views",
        alt="Three fields. Left a coil of bare copper wire. Middle touching balls in packed layers, seen from the side, each layer in the hollows of the one below. Right a cube with small balls at its corners and in the "
            "middles of its faces, with 361.5 pm at one edge and the symbol F m 3 bar m.")
def views(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("what you see", "the particles", "the symbols")):
        x = 0.1 + 4.5 * k
        c.rounded_rect(x, 0.75, x + 4.2, 6.7, 0.15, color=GREY, width=0.7, fill="#F6F8FA" if k == 0 else "#FFFFFF")
        words(c, x + 2.1, 0.38, name, colour="mutedtext")
    turns = np.linspace(0, 2 * math.pi * 5, 420)
    way = [(2.2 + (1.45 + 0.035 * math.sin(3.1 * t)) * math.cos(t), 2.75 + 0.27 * t / (2 * math.pi) + 0.62 * math.sin(t)) for t in turns]
    way += [(3.65 + 0.1 * q, way[-1][1] + 0.55 * q) for q in (0.35, 0.8, 1.4, 2.0, 2.6)]
    n = 42                                                        # half a turn: first the far halves from below to above, then the near ones
    parts = [way[i:i + n + 1] for i in range(0, 420, n)]
    parts[-1] = parts[-1] + way[420:]
    order = [*range(0, len(parts), 2), *range(1, len(parts), 2)]
    for i in order:
        c.path(parts[i], color="#6E3516", width=5.4)
        c.path(parts[i], color=COPPER, width=4.2)
        c.path([(p[0], p[1] + 0.025) for p in parts[i]], color="#EBB48F", width=1.1)
    d = 0.82
    cu = "#D99A72"
    s = Space(Cell(1.0), d, (6.7, 3.72), 14, 24, centre=(0, 0, 0))
    lattice = []
    for k in range(5):
        push = np.array([0.5, R3 / 6]) * (k % 3)
        for i in range(-7, 8):
            for j in range(-5, 6):
                p = np.array([i + j / 2 + push[0], j * R3 / 2 + push[1]])
                if abs(p[0]) < 1.65 and abs(p[1]) < 1.35:
                    lattice.append(np.array([*p, (k - 2) * RISE]))
    for p in sorted(lattice, key=lambda p: float(p @ s.eye)):
        globe(c, s.on(p), d / 2, cu)
    s = Space(Cell(361.5), 2.05 / 361.5, (11.15, 4.35), -24, 16)
    s.frame()
    for p in np.ndindex(3, 3, 3):
        if sum(p) % 2 == 0:
            s.ball(np.array(p) / 2, cu, 0.17)
    s.draw(c)
    x, y = (np.array(s.xy((0, 0, 0))) + np.array(s.xy((1, 0, 0)))) / 2
    words(c, x - 0.1, y - 0.42, "361.5 pm")
    c.label((11.2, 1.4), r"Fm\bar 3m", pos="center", color=FIRST, size="huge")
