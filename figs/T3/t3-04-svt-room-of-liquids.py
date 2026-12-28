"""T3, Chapter 4, fig:svt-room. Twelve liquids and one solid in the room of the three numbers, seen from one side."""

import math

from _t3 import GREY, MASS, ROUND, STRUT, page, words
from _t3_04 import LIQUIDS, NUMBER, SOLID, dot

from chb.figlib import figure

TURN, TILT, CM, MIDDLE = 28, 22, 0.232, (22.0, 8.0, 33.0)
SIDE = {1: "right", 2: "right", 3: "right", 4: "left", 5: "above", 6: "right", 7: "left", 8: "right", 9: "right", 10: "above", 11: "right", 12: "right"}


def place(d, p, h):
    """A point of the room on the page. The third number runs to the right, the second one up, twice the first one to the reader."""
    x, y, z = h - MIDDLE[0], p - MIDDLE[1], 2 * d - MIDDLE[2]
    a, b = math.radians(TURN), math.radians(TILT)
    depth = z * math.cos(a) - x * math.sin(a)
    return 6.6 + CM * (x * math.cos(a) + z * math.sin(a)), 4.25 + CM * (y * math.cos(b) - depth * math.sin(b))


@figure("t3-04-svt-room-of-liquids", size=(5.3, 3.4), kind="graph", aspect="auto",
     alt="A box in space with three axes: moving clouds toward the reader, charged ends upward, hydrogen bonds to the right. Twelve numbered points stand on thin posts. Water, number 1, stands far out at the top right. Hexane and heptane, 10 and 9, lie on the floor in the corner. The three alcohols, 2, 3 and 4, stand in the middle. A violet square, the invented solid, stands among them.")
def room(c):
    page(c, 5.3, 3.4)
    corners = {(i, j, k): place((14, 19)[i], (0, 16)[j], (0, 44)[k]) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    for a, p in corners.items():
        for n in range(3):
            b = tuple(1 if m == n else a[m] for m in range(3))
            if b != a:
                c.segment(p, corners[b], color=GREY if a == (0, 0, 0) or (a[1] == 0 and b[1] == 0) else "light", width=0.8)
    for h in range(10, 44, 10):
        c.segment(place(14, 0, h), place(19, 0, h), color="light", width=0.5)
    for d in range(15, 19):
        c.segment(place(d, 0, 0), place(d, 0, 44), color="light", width=0.5)
    for h in range(10, 41, 10):
        p = place(19, 0, h)
        c.text((p[0] - 0.05, p[1] - 0.05), STRUT + str(h), pos="below", size="small", color="mutedtext", gap=0.03)
    for p in (0, 8, 16):
        q = place(14, p, 0)
        c.text((q[0] - 0.05, q[1]), STRUT + str(p), pos="left", size="small", color="mutedtext", gap=0.05)
    for d in (15, 17, 19):
        q = place(d, 0, 0)
        c.text((q[0] - 0.1, q[1] - 0.12), STRUT + str(d), pos="left", size="small", color="mutedtext", gap=0.05)
    q = place(19, 0, 24)
    c.text((q[0] - 0.1, q[1] - 0.55), STRUT + "hydrogen bonds, $\\delta_\\mathrm{H}$", pos="below", gap=0)
    c.text((0.25, 0.75), STRUT + "moving clouds, $\\delta_\\mathrm{D}$", pos="right", gap=0)
    q = place(14, 16, 0)
    c.text((q[0] - 0.6, q[1] + 0.55), STRUT + "charged ends, $\\delta_\\mathrm{P}$", pos="right", gap=0)
    for v in LIQUIDS.values():
        d, p, h = v.place
        top, foot = place(d, p, h), place(d, 0, h)
        c.segment(foot, top, color=MASS, width=0.6)
        dot(c, foot, "dot", GREY, 0.03)
    for name, v in LIQUIDS.items():
        top, n = place(*v.place), NUMBER[name]
        dx, dy = {"right": (0.3, 0), "left": (-0.27, 0), "above": (0, 0.33)}[SIDE[n]]
        if n > 1:
            c.circle((top[0] + dx, top[1] + dy), 0.16, fill="white", color=None)
        words(c, top[0] + dx, top[1] + dy, str(n), size="small")
    for v in LIQUIDS.values():
        dot(c, place(*v.place), "dot", MASS, 0.1)
    d, p, h = SOLID
    top = place(d, p, h)
    c.segment(place(d, 0, h), top, color=ROUND, width=0.9)
    dot(c, top, "square", ROUND, 0.13)
    words(c, top[0] - 0.05, top[1] + 0.42, "solid", colour=ROUND)
    words(c, 13.2, 8.3, "liquids from a table of 2021, solid invented", pos="left", colour="mutedtext")
