"""F7, Chapter 11, fig:oct-square-from. Two ligands lose their hold, and the pair comes apart."""

from _f7_11 import FLAT4, MIRROR, NAME, SIX, TURN, balls, edges, page, paint, sticks, value

from chb.figlib import FULL, figure


def hold(name, w):
    return sum((w if abs(p[2]) == 1 else 1) * value(name, p) ** 2 for p in SIX)


@figure("f7-11-square-from-octahedron", size=(FULL, 2.7), kind="graph",
        alt="Left: six balls round a metal atom, the upper and the lower one are pale. Right: a graph of the strength against the hold of these two balls, from 1 to 0. The line for x squared minus y squared stays at 3. The line for z squared falls from 3 to 1. The line for xy, xz and yz stays at 0.")
def fade(c):
    page(c, FULL, 2.7)
    v = (28, 20, 1.55, (2.4, 3.5))
    paint(edges(c, v, color="#E2E8F0") + sticks(c, v, FLAT4) + sticks(c, v, ((0, 0, 1), (0, 0, -1)), color="#E2E8F0", metal=False)
          + balls(c, v, FLAT4, r=0.17) + balls(c, v, ((0, 0, 1), (0, 0, -1)), r=0.17, fill="#FDF3DC", edge="#D6B26A"))
    left, low, w, h = 6.3, 1.4, 4.6, 1.45

    def at(k, s):
        return (left + w * (1 - k), low + h * s)

    c.segment(at(1, 0), at(1, 3.3), width=0.9)
    c.segment(at(1, 0), at(0, 0), width=0.9)
    for s in range(4):
        c.text((left - 0.3, low + h * s), str(s), size="small")
        if s:
            c.segment(at(1, s), at(0, s), color="#E2E8F0", width=0.7)
    for k, word in ((1, "1"), (0.5, r"\tfrac12"), (0, "0")):
        c.segment((at(k, 0)[0], low - 0.08), at(k, 0), width=0.8)
        c.label((at(k, 0)[0], low - 0.42), word, pos="center", size="small")
    c.text((left + w / 2, 0.35), "hold of the two on z", size="small", color="mutedtext")
    c.text((left + 0.1, 6.45), "strength", size="small", pos="right", gap=0)
    for n, color, words in (("x2", MIRROR, NAME["x2"]), ("z2", MIRROR, NAME["z2"]), ("xy", TURN, "xy,\\; xz,\\; yz")):
        a, b = hold(n, 1), hold(n, 0)
        c.segment(at(1, a), at(0, b), color=color, width=1.9)
        c.label((left + w + 0.2, low + h * b), words, pos="right", gap=0, size="small", color=color)
