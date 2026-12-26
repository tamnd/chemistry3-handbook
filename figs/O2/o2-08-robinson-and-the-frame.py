"""O2, Chapter 8, fig:mic-frame. Two rings that share a side, and the empty frame of four rings."""

from _o2_08 import FULL, figure, math, np, page, panel, piece, say, step

H = 2.1
S = math.sqrt(3) / 2


@figure("o2-08-robinson-and-the-frame", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, two rings of six that share a side, with a C=O and a C=C in one of them. Right, an empty frame of four rings that share sides, three with six atoms and one with five. It has no other atom on it.")
def frame(c):
    page(c, FULL, H)
    panel(c, 0.05, 0.75, 5.3, 5.28)
    panel(c, 5.45, 0.75, 13.41, 5.28)
    piece(c, step("ring-act-three-water"), 2, 2.7, 3.0, bond=0.95, only=[0], pairs=())
    say(c, 2.7, 0.35, "two rings share a side")
    say(c, 9.43, 0.35, "three rings of six and one of five")
    r, x, y = 0.92, 7.0, 2.35
    middle = [(0, 0), (2 * S, 0), (3 * S, 1.5)]
    rings = [[(a + math.sin(math.pi * k / 3), b + math.cos(math.pi * k / 3)) for k in range(6)] for a, b in middle]
    left, d = 4 * S, 1 / (2 * math.tan(math.pi / 5))
    big = 1 / (2 * math.sin(math.pi / 5))
    rings.append([(left + d - big * math.cos(math.radians(36 + 72 * k)), 1.5 + big * math.sin(math.radians(36 + 72 * k))) for k in range(5)])
    done = set()
    for ring in rings:
        for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
            key = frozenset((tuple(np.round(p, 3) + 0.0), tuple(np.round(q, 3) + 0.0)))
            if key not in done:
                done.add(key)
                c.segment((x + r * p[0], y + r * p[1]), (x + r * q[0], y + r * q[1]), color="ink", width=1.4)
