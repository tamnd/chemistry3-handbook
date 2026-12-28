"""T2, Chapter 12, fig:mbr-zeolite-cage. The large room of a zeolite with the shape of faujasite, computed from truncated octahedra that are joined by prisms."""

import math

from _t2 import HEAT, MAIN, MARK, page, says, tint, words
from _t2_12 import CARBON, carbon, ring

from chb.figlib import FULL, figure


@figure("t2-12-zeolite-cage", size=(FULL, 3.2), kind="crystal",
        alt="A cage of lines and corners, nearly round, seen from the side. Lines form rings of four, six and twelve corners. One "
            "of the four large rings is drawn thicker as a door. A small molecule of carbon dioxide sits in the room.")
def views(c):
    page(c, FULL, 3.2)
    edge = 3.1                                                           # angstrom between two corners, so that the cube is 24.7
    u = edge / math.sqrt(2)
    join = (2 * math.sqrt(3) + math.sqrt(2)) * u
    cube = 4 * join / math.sqrt(3)
    assert abs(cube - 24.7) < 0.1
    ball = [tuple(s * v for s, v in zip(sg, p)) for p in {(a, b, d) for a in (0, 1, 2) for b in (0, 1, 2) for d in (0, 1, 2) if a + b + d == 3 and len({a, b, d}) == 3} for sg in [(i, j, k) for i in (1, -1) for j in (1, -1) for k in (1, -1)]]
    ball = list(set(ball))
    assert len(ball) == 24
    q = cube / 4
    sites = [tuple(q * v for v in s) for s in {(2 * i + o, 2 * j + o, 2 * k + o) for i in range(-1, 4) for j in range(-1, 4) for k in range(-1, 4) for o in (0, 1) if (i + j + k) % 2 == 0}]
    mid = (2 * q, 2 * q, 2 * q)
    room = {tuple(round(s[i] + u * v[i] - mid[i], 3) for i in range(3)) for s in sites for v in ball}
    room = sorted(room, key=lambda p: math.hypot(*p))[:48]
    far = math.hypot(*room[-1])
    pairs = [(p, w) for i, p in enumerate(room) for w in room[i + 1:] if abs(math.dist(p, w) - edge) < 0.05]
    assert len(pairs) == 72                                              # each corner of the room has three neighbours in its wall
    A, B = math.radians(20), math.radians(14)
    def look(p):
        x, y, z = p
        x, y = x * math.cos(A) - y * math.sin(A), x * math.sin(A) + y * math.cos(A)
        y, z = y * math.cos(B) - z * math.sin(B), y * math.sin(B) + z * math.cos(B)
        k = 0.34 * (1 + y * -0.012)
        return (4.6 + k * x, 4.05 + k * z), y
    depth = lambda y: 0.75 * (y + far) / (2 * far)                       # far lines are paler
    ways = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    along = lambda p, w: sum(a * b for a, b in zip(p, w))
    doors = max(([[p for p in room if max(ws, key=lambda w: along(p, w)) == w] for w in ws] for ws in (ways, [tuple(-a for a in w) for w in ways])), key=lambda ds: sum(sum((p in d) and (w in d) for p, w in pairs) == 12 for d in ds))
    assert [len(d) for d in doors] == [12] * 4 and all(sum((p in d) and (w in d) for p, w in pairs) == 12 for d in doors)   # four closed rings of twelve
    door = min(doors, key=lambda r: sum(look(p)[1] for p in r))
    for p, w in sorted(pairs, key=lambda e: -(look(e[0])[1] + look(e[1])[1])):
        (a, da), (b, db) = look(p), look(w)
        thick = p in door and w in door
        c.segment(a, b, color=HEAT if thick else tint(CARBON, depth((da + db) / 2)), width=2.4 if thick else 1.7, layer=MARK if thick else MAIN)
    for p in sorted(room, key=lambda p: -look(p)[1]):
        a, d = look(p)
        c.circle(a, 0.085, fill=tint(CARBON, depth(d)), color=tint(CARBON, depth(d)), width=0.3, layer=MARK if d < 0 else MAIN)
    carbon(c, 3.85, 4.25, 0.5, r=0.24)
    words(c, 9.0, 5.9, ["the red ring: one of", "four doors, 7.4 Å wide"], pos="right", colour=HEAT)
    words(c, 9.0, 4.3, ["the room: 12 Å wide,", "48 corners"], pos="right")
    words(c, 9.0, 2.7, ["a molecule of carbon", "dioxide, about to scale"], pos="right", colour=CARBON)
    says(c, 13.2, 0.35, "computed from the ideal shape")
