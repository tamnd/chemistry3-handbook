"""S1, Front matter, fig:s1-map. A house with twelve rooms: eleven chapters and the last room, where Teddy waits."""

from itertools import pairwise

import numpy as np
from _s1 import CM, INK, Art, box, drop, page, pot, table, teddy, thing
from _s1_00 import towelling
from _s1_03 import sock
from _s1_04 import coat
from _s1_05 import cat, frame, shine
from _s1_06 import floats, tub
from _s1_07 import can, magnet
from _s1_08 import towel_move
from _s1_09 import heap, pool, tray
from _s1_10 import jumper, sheep
from _s1_11 import arrow, news, paper_roll

from chb.figlib import FULL, figure

COLOURS = "real"
W, H, GAP = 3.02, 2.4, 0.12
WALLS = ("#FDEBD0", "#E3F0FA", "#E9F4E4", "#FBE6EE")


def room(k):
    """The lower left corner of room k. The way goes to the right, up, to the left, up and to the right."""
    row, i = divmod(k - 1, 4)
    return 0.45 + (W + GAP) * (i if row != 1 else 3 - i), 0.2 + (H + GAP) * row


@figure("s1-00-map", size=(FULL, 3.6), kind="drawing",
        alt="A house with a red roof and three floors of four rooms. A dashed way with an arrow goes from room 1 at the lower left to room 12 at the upper right. The rooms have a chocolate teapot, a "
            "chair with a pan, a sock, Teddy in a yellow raincoat, a cat behind a window, an apple in a tub of water on a table, a magnet at a can, a towel in two hands, water and a heap on trays, "
            "a sheep with a jumper, a newspaper with a roll of paper, and Teddy with three cloths.")
def the_map(c):
    page(c, FULL, 3.6)
    a, top = Art(c), 0.2 + 3 * (H + GAP)
    a.shape(np.array([(0.05, top), (13.4, top), (11.6, CM * 3.6 - 0.1), (1.85, CM * 3.6 - 0.1)]), "#D9534A", "#7E2A24", 1.4)
    for q in (0.38, 0.72):
        a.stroke([(0.05 + 1.8 * q, top + q * 1.35), (13.4 - 1.8 * q, top + q * 1.35)], "#B8423A", 1.2, soft=False)
    a.shape(box(0.3, 0.05, 13.15, top, 0.05), "#8A6A4C", "#4A3B30", 1.3)
    for k in range(1, 13):
        x, y = room(k)
        a.shape(box(x, y, x + W, y + H, 0.06), WALLS[(k + (k - 1) // 4) % 4], None)
        a.shape(box(x, y, x + W, y + 0.42, 0.02), "#E9D9BE", None)
    way = []
    for k in range(1, 13):
        x, y = room(k)
        way.append((x + W / 2, y + 0.2))
    way[0], way[-1] = (way[0][0] - 0.9, way[0][1]), (way[-1][0] - 1.5, way[-1][1])
    out = [way[0]]
    for i, j in ((3, 4), (7, 8)):                            # a ladder to the next floor, at the outer wall
        d = 1 if i == 3 else -1
        x = way[i][0] + d * 1.32
        for y in np.arange(way[i][1] + 0.1, way[j][1] + 0.1, 0.24):
            a.stroke([(x - 0.13, y), (x + 0.13, y)], "#7A4B22", 1.8, soft=False)
        for s in (-0.13, 0.13):
            a.stroke([(x + s, way[i][1]), (x + s, way[j][1] + 0.35)], "#7A4B22", 1.8, soft=False)
        out += [(x - d * 0.2, way[i][1]), (x - d * 0.2, way[j][1])]
        way[j] = (x - d * 0.2, way[j][1])
    out.append(way[-1])
    for p, q in pairwise(out):
        p, q = np.array(p, float), np.array(q, float)
        n = max(int(np.hypot(*(q - p)) / 0.3), 1)
        if abs(p[0] - q[0]) < 0.01:
            continue
        for t in range(n):
            a.stroke([p + (q - p) * t / n, p + (q - p) * (t + 0.55) / n], "#C2562E", 2.6, soft=False)
    arrow(a, [out[-1], (out[-1][0] + 0.42, out[-1][1])], width=3.0, head=0.25)

    def at(k, dx=0.0, dy=0.45, s=0.6, turn=0):
        x, y = room(k)
        return Art(c, (x + W / 2 + dx, y + dy), s, turn=turn)
    pot(at(1, 0.1, 0.45, 0.5), "chocolate")
    thing(at(2, -0.35, 0.45, 0.72), "chair", "wood")
    thing(at(2, 0.6, 0.45, 0.4), "pan", "metal")
    sock(at(3, -0.65, 1.1, 0.75), 1.0)
    left, right = (-1.7, 1.6), (1.7, 1.6)
    x, y = room(4)
    coat(teddy(c, (x + W / 2 - 0.05, y + 0.4), 0.36, left, right, sit=False), "raincoat", left, right)
    for dx, dy in ((-0.95, 1.2), (0.8, 1.5), (-0.75, 0.75), (0.72, 0.8)):
        drop(a, (x + W / 2 + dx, y + dy), 0.09)
    x, y = room(5)
    f = Art(c)
    frame(f, x + 1.05, y + 0.85, x + 2.35, y + 2.05, "clear")
    cat(Art(c, (x + 1.62, y + 0.88), 0.37))
    shine(f, x + 1.05, y + 0.85, x + 2.35, y + 2.05)
    x, y = room(6)
    table(c, x + 0.72, x + 2.88, y + 1.05, 0.25, leg=y + 0.42)
    with tub(c, x + 1.8, y + 0.92, 0.8, 1.0, 0.55) as (t, _):
        floats(c, "apple", x + 1.8, t, 0.42)
    can(at(7, 0.0, 0.42, 0.52), "steel")
    magnet(at(7, 0.0, 1.98, 0.52))
    towel_move(at(8, 0.1, 1.2, 0.62), "twist")
    tray(at(9, -0.55, 0.75, 0.72))
    pool(at(9, -0.55, 0.77, 0.6), 0.85)
    tray(at(9, 0.8, 0.75, 0.62))
    heap(at(9, 0.8, 0.72, 0.6), "sand", 0.75)
    sheep(at(10, -0.6, 0.45, 0.42))
    jumper(at(10, 0.78, 0.55, 0.5))
    news(at(11, -0.6, 0.45, 0.62))
    paper_roll(at(11, 0.65, 1.0, 0.38))
    x, y = room(12)
    a.stroke([(x + 1.5, y + 2.1), (x + 2.92, y + 2.1)], "#7A4B22", 2.4, soft=False)
    for dx, m in ((1.75, "cloth"), (2.21, "wool")):
        a.made(box(x + dx - 0.2, y + 1.0, x + dx + 0.2, y + 2.1, 0.03), m, step=0.6)
    towelling(a, x + 2.47, y + 1.0, x + 2.87, y + 2.1)
    teddy(c, (x + 0.98, y + 0.36), 0.27)
    for k in range(1, 13):
        x, y = room(k)
        x += 0.82 if k == 8 else 0.36                       # the ladder stands in the corner of room 8
        a.dot((x, y + H - 0.36), 0.3, INK, None)
        c.text((x, y + H - 0.36), rf"\textbf{{{k}}}", color="white", size="large")
