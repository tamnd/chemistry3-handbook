"""P5, Chapter 9, fig:cfl-carrot-box. The levels at the border: a free box, a box with a wavy floor, and the measured jump."""

import math

from _p5_09 import BOX, FULL, JUMP, W, figure, np, page, say, says, visible
from _rows_09 import wave_floor

H = 3.0
S = 0.72                                             # centimetres for one eV


def fitted(goal=2.75):
    low, high = 0.0, 12.0
    for _ in range(18):
        m = (low + high) / 2
        e = wave_floor(m)
        low, high = (m, high) if e[11] - e[10] < goal else (low, m)
    return wave_floor((low + high) / 2)


@figure("p5-09-carrot-in-a-box", size=(FULL, H), kind="energy-profile",
        alt="Three columns of energy levels. Left, over a flat floor, the highest filled level and the lowest empty one are 1.30 eV apart. Middle, over a floor that goes up and down, the filled level has moved down and the empty one up, and they are 2.75 eV apart. Right, two levels with the measured jump of 2.75 eV and a blue arrow.")
def draw(c):
    page(c, FULL, H)
    free = np.array([BOX * n * n / 2.583**2 for n in range(1, 16)])
    wavy = fitted()
    y0 = 4.35
    for k, (e, t) in enumerate(((free, "free box"), (wavy, "floor with the bonds"), (None, "measured"))):
        x = 0.7 + 4.45 * k
        say(c, x + 1.3, 7.2, t, pos="center")
        ys = (-2.75 / 2, 2.75 / 2) if e is None else [v - (e[10] + e[11]) / 2 for v in e[8:14]]
        for j, v in enumerate(ys):
            if abs(v) > 3.35:
                continue
            y = y0 + S * v
            c.segment((x, y), (x + 2.6, y), width=1.5)
            if v < 0:
                c.arrow((x + 0.3, y - 0.18), (x + 0.3, y + 0.22), width=0.8)
                c.arrow((x + 0.47, y + 0.18), (x + 0.47, y - 0.22), width=0.8)
        gap = 1.30 if k == 0 else 2.75
        c.arrow((x + 1.5, y0 - S * gap / 2), (x + 1.5, y0 + S * gap / 2), color=JUMP if k == 0 else visible(451), width=1.7)
        say(c, x + 1.65, y0, f"{gap:.2f} eV")
        if k < 2:
            pts = [(x + 2.6 * j / 200, 1.15 + (0 if k == 0 else -0.16 * math.cos(math.pi * (23 * j / 200 - 1.5)))) for j in range(201)]
            c.path(pts, width=1.1)
            for a in (x, x + 2.6):
                c.segment((a, 1.0), (a, 1.65), width=1.6)
    for k in range(2):
        for a, b in ((-1.3 / 2 if k == 0 else -1.375, -1.375), (1.3 / 2 if k == 0 else 1.375, 1.375)):
            c.segment((3.35 + 4.45 * k, y0 + S * a), (5.1 + 4.45 * k, y0 + S * b), color="mutedtext", width=0.5, dash="dashed")
    say(c, 9.6, 1.6, "light of 451 nm")
    say(c, 0.7, 0.45, "the floor of the box", color="mutedtext")
    says(c, W - 0.3, 0.45, "computed, with a fitted height of the waves")
