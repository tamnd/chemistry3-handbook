"""B3, Chapter 2, fig:dhm-paper-helix. The paper ladder of the lab: 6 cm wide, rails of 21.5 cm, eight rungs. A rail keeps its length, so the height falls with the turn. It is turned like the molecule, right-handed."""

import math

from _b3 import DNA, EDGE, page, tint
from _b3_01 import words
from chb.figlib import FULL, figure

S, RAIL, RADIUS = 0.305, 21.5, 3.0


def height(turn):
    return math.sqrt(RAIL ** 2 - (2 * math.pi * RADIUS * turn) ** 2)


@figure("b3-02-paper-helix", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Three ladders of paper at one scale. The flat one is 21.5 centimetres high and 6 wide, with eight rungs. After half a turn it is 19.3 centimetres high and its rails cross once. After one turn it is 10.3 centimetres high, its rails cross twice and its rungs lie close to each other.")
def paper_helix(c):
    page(c, FULL, 3.2)
    y0 = 1.0
    for x, turn, want, name in ((2.3, 0, 21.5, "flat"), (6.9, 0.5, 19.3, "half a turn"), (11.2, 1, 10.3, "one turn")):
        h = height(turn)
        if abs(h - want) > 0.06:
            raise ValueError(f"{h} is not the height of the text")
        at = lambda u, s, h=h, turn=turn, x=x: (x + s * S * RADIUS * math.cos(2 * math.pi * turn * u), y0 + S * h * u, -s * math.sin(2 * math.pi * turn * u))
        parts = []
        for k in range(8):
            u = (k + 0.03 * (3.5 - k) / 3.5) / 7
            parts.append((0, [at(u, -1)[:2], at(u, 1)[:2]], tint(DNA, 0.62), 5.0))
        for s, ink in ((1, tint(DNA, 0.35)), (-1, DNA)):
            for k in range(42):
                p = [at((k + j / 2) / 42, s) for j in range(3)]
                parts.append((p[1][2] or -0.001 * s, [q[:2] for q in p], ink, 4.2))
        for _, pts, ink, width in sorted(parts, key=lambda q: q[0]):
            c.path(pts, color=ink, width=width)
        if turn == 0:
            for s, a, b in ((-1, 2.6, 3.6), (1, 4.2, 3.2)):
                c.arrow((x + s * S * RADIUS, a), (x + s * S * RADIUS, b), color="white", width=1.4)
            c.arrow((x - S * RADIUS, 7.85), (x + S * RADIUS, 7.85), color=EDGE, width=0.9, both=True)
            words(c, x + 0.1 + S * RADIUS, 7.85, "6 cm", "right")
        v = x - S * RADIUS - 0.4
        c.arrow((v, y0), (v, y0 + S * h), color=EDGE, width=0.9, both=True)
        words(c, v - 0.1, y0 + S * h / 2, f"{want} cm", "left")
        words(c, x, 0.4, name)
