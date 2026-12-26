"""B1, Chapter 12, fig:dna-spots. The still picture of interactive/spots-from-a-screw: a screw with ten steps of 0.34 nm, and its spots."""

import math

import numpy as np
from _b1 import DNA, page
from _b1_12 import GREY, HOT, SECOND, film, level, paint, say
from chb.figlib import FULL, figure

H, S, STEP, COUNT = 3.0, 0.062, 0.34, 10


@figure("b1-12-spots-from-a-screw", size=(FULL, H), kind="graph",
        alt="Left, a screw of two bands that runs upward, dark and light blue, with marks for the turn of 3.4 nanometres and for one step of 0.34. Right, a film with a cross of grey spots on level lines, and a strong spot on line 10. A bracket at the edge of the film shows the distance of the first line from the middle, 4.5 millimetres, and another one the height of line 10, 50.8 millimetres.")
def f(c):
    page(c, FULL, H)
    turn, k = STEP * COUNT, 0.95
    x, low, high = 2.6, 0.75, 7.0
    pieces = []
    for shift, ink in ((0.0, DNA), (3 / 8 * turn, SECOND)):
        z = np.linspace(0, (high - low) / k, 200)
        a = 2 * math.pi * (z - shift) / turn + 0.6
        q = np.stack([x - k * np.cos(a), low + k * z], axis=1)
        for i in range(0, 198, 2):
            pieces.append((math.sin(a[i + 1]), ink, 4.4, q[i:i + 3]))
    paint(c, pieces)
    c.path([(x - 1.35, 1.6), (x - 1.35, 1.6 + k * turn)], color="ink", width=0.8, arrow="<->")
    say(c, x - 1.5, 1.6 + k * turn / 2 + 0.25, "turn", "ink", "left")
    say(c, x - 1.5, 1.6 + k * turn / 2 - 0.25, "3.4 nm", "ink", "left")
    for i in range(COUNT + 1):
        c.segment((x + 1.2, 1.6 + k * STEP * i), (x + 1.4, 1.6 + k * STEP * i), color=GREY, width=0.8)
    say(c, x + 1.55, 1.6 + k * STEP * 4.5 + 0.25, "ten steps", GREY, "right")
    say(c, x + 1.55, 1.6 + k * STEP * 4.5 - 0.25, "of 0.34 nm", GREY, "right")
    o = (9.35, 3.85)
    film(c, o, S, STEP, COUNT)
    e = o[0] + S * 46 + 0.12
    for n, words in ((1, "line 1"), (10, "line 10")):
        y = o[1] + S * level(n, turn)
        c.segment((e, y), (e + 0.2, y), color=HOT, width=0.9)
        say(c, e + 0.3, y + (0.22 if n == 1 else 0.2), words, HOT, "right")
        say(c, e + 0.3, y - (0.22 if n == 1 else 0.25), f"{level(n, turn):.1f} mm", HOT, "right")
