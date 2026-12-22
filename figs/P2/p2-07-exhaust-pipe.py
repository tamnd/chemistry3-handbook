"""P2, Chapter 7, fig:cat-exhaust-pipe. The converter in three steps: the block in the pipe, one of its channels, the wall.

The channels are those of aoyama2024: 600 to a square inch, with walls of 4.3 thousandths of an inch; grains of 26 nm. The
layer on the wall has the thickness that 110 g of it on a litre of block give when a litre of the layer weighs 1.2 kg."""

import math
import random

from _p2_07 import MARK, RED

from chb.figlib import BACK, FULL, figure, tint

PITCH = 25.4 / math.sqrt(600)                          # mm, from the middle of one wall to the next
WALL = 4.3 * 0.0254                                    # mm
AREA = 4 * (PITCH - WALL) / PITCH ** 2         # 1/mm, which is m^2 of wall for one litre of block
assert round(PITCH, 2) == 1.04 and round(WALL, 2) == 0.11 and round(AREA, 2) == 3.45


@figure("p2-07-exhaust-pipe", size=(FULL, 2.7), panels=3, share=False, kind="apparatus",
        alt="Three pictures, each a part of the one before. Left: a pipe that gets wide in the middle and holds a block with many "
            "fine channels; gas goes in at the left and comes out at the right. Middle: nine square channels, each about one "
            "millimetre wide, with a thin layer on the walls. Right: the layer near by, lumps of oxide with small round grains "
            "of metal on them.")
def exhaust_pipe(a, b, d):
    rnd = random.Random(7)
    pipe = [(0, 4.1), (1.6, 4.1), (2.7, 6), (7.3, 6), (8.4, 4.1), (10, 4.1)]
    low = [(x, 6.6 - y) for x, y in pipe]
    a.path(pipe + low[::-1], closed=True, color=None, layer=BACK, fill=tint("#8A8A8A", 0.85))
    a.path([(2.9, 0.75), (7.1, 0.75), (7.1, 5.85), (2.9, 5.85)], closed=True, width=0.8, fill="white")
    for i in range(1, 12):
        y = 0.75 + 5.1 * i / 12
        a.segment((2.9, y), (7.1, y), color="muted", width=0.5)
    a.path(pipe, width=1.2)
    a.path(low, width=1.2)
    a.arrow((0.1, 3.3), (2.3, 3.3), color=RED, width=1.2)
    a.arrow((7.7, 3.3), (9.9, 3.3), color=MARK, width=1.2)
    a.text((1.0, 6.5), "CO, NO", color=RED)
    a.text((9.0, 6.5), "CO₂, N₂", color=MARK)
    a.caption = "the block in the pipe"
    n, coat = 3, 0.045
    size = n * PITCH + WALL
    b.path([(0, 0), (size, 0), (size, size), (0, size)], closed=True, color="ink", width=0.7, fill=tint("#8A8A8A", 0.55))
    for i in range(n):
        for j in range(n):
            x, y, w = WALL + i * PITCH, WALL + j * PITCH, PITCH - WALL
            b.path([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], closed=True, color=None, fill="#A8651E")
            x, y, w = x + coat, y + coat, w - 2 * coat
            b.path([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], closed=True, color=None, fill="white")
    b.segment((WALL, size + 0.14), (PITCH, size + 0.14), width=0.9)
    for x in (WALL, PITCH):
        b.segment((x, size + 0.07), (x, size + 0.21), width=0.9)
    b.text((PITCH + 0.05, size + 0.14), "0.93 mm", pos="right", gap=3)
    b.caption = "nine of its channels"
    # the layer: lumps of oxide, and grains of the metal on them, 26 nm wide in a picture 300 nm wide
    lumps = [(x + rnd.uniform(-6, 6), y + rnd.uniform(-6, 6), rnd.uniform(27, 34)) for y in (12, 56, 100, 144)
             for x in range(10 + (y // 44 % 2) * 26, 300, 52)]
    for x, y, r in lumps:
        d.circle((x, y), r, color="#A8651E", width=0.5, fill=tint("#A8651E", 0.7))
    top = [q for q in lumps if q[1] > 130]
    for x, y, r in top:
        t = rnd.uniform(60, 120)
        d.circle((x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))), 13, width=0.7, fill="#5F6B73")
    for x, y, r in rnd.sample([q for q in lumps if q[1] < 130], 7):
        d.circle((x + r * 0.6, y + r * 0.6), 13, width=0.7, fill="#5F6B73")
    d.segment((200, 235), (300, 235), width=0.9)
    for x in (200, 300):
        d.segment((x, 229), (x, 241), width=0.9)
    d.text((196, 235), "100 nm", pos="left", gap=2)
    d.caption = "the layer on a wall"
