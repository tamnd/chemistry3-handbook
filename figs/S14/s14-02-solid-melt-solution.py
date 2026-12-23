"""S14, Chapter 2, fig:giv-solid-melt-solution. The same salt as a solid, as a melt and in water, each between two plates."""

import math

import numpy as np
from _s14_02 import MINUS, PLUS, STRUT, ion, page, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph

W, HIGH, BASE = 3.7, 2.35, 1.1
# the melt: places by hand, with room for the arrow of each ion. The last entry says whether it is a plus.
MELT = ((0.72, 2.05, 1), (1.66, 1.98, 1), (2.46, 2.03, 0), (0.92, 1.5, 1), (1.6, 1.42, 0), (2.78, 1.46, 0), (0.48, 0.92, 0), (1.86, 0.86, 1), (2.92, 0.9, 1), (0.8, 0.36, 1),
        (1.5, 0.33, 0), (2.76, 0.36, 0))


def spread(radii, seed, x0, avoid=0.06):
    """Places without overlap inside a box, the same at each run."""
    rng, out = np.random.default_rng(seed), []
    for r in radii:
        for _ in range(20000):
            p = rng.uniform((x0 + r + 0.16, BASE + r + 0.05), (x0 + W - r - 0.16, BASE + HIGH - r - 0.05))
            if all(math.dist(p, q) > r + s + avoid for q, s in out):
                out.append((p, r))
                break
        else:
            raise ValueError("no room")
    return [p for p, _ in out]


def circuit(c, x, bright):
    top = BASE + HIGH + 0.25
    for u, words in ((x, "-"), (x + W, "+")):
        c.segment((u, BASE), (u, top), color="ink", width=3.2)
        c.label((u + (0.24 if words == "-" else -0.24), top + 0.0), words, pos="center", color=MINUS if words == "-" else PLUS)
    y = top + 0.75
    c.path([(x, top), (x, y), (x + 0.9, y)], width=1.0)
    ph.battery(c, (x + 0.9, y), (x + 1.5, y), size=0.18, plate=0.36, signs=False)
    c.path([(x + 1.5, y), (x + 2.16, y)], width=1.0)
    c.path([(x + 2.84, y), (x + W, y), (x + W, top)], width=1.0)
    m = (x + 2.5, y)
    c.circle(m, 0.34, fill="#FFD84D" if bright else "#6B7280", color="ink", width=1.0)
    if bright:
        for k in range(8):
            a = math.radians(45 * k)
            c.segment((m[0] + 0.43 * math.cos(a), m[1] + 0.43 * math.sin(a)), (m[0] + 0.58 * math.cos(a), m[1] + 0.58 * math.sin(a)), color="#C99700", width=1.3)


def walk(c, spots, plus_of, radius):
    for k, (x, y) in enumerate(spots):
        plus = plus_of(k)
        r = radius(k)
        ion(c, x, y, plus, r)
        s = -1 if plus else 1
        c.arrow((x + s * (r + 0.01), y), (x + s * (r + 0.34), y), color=PLUS if plus else MINUS, width=1.3)


def molecule(c, x, y, turn):
    for s in (-52, 52):
        a = math.radians(turn + s)
        c.circle((x + 0.15 * math.cos(a), y + 0.15 * math.sin(a)), 0.075, fill="white", color="muted", width=0.5)
    c.circle((x, y), 0.12, fill="#C7CDD4", color="muted", width=0.5)


@figure("s14-02-solid-melt-solution", size=(FULL, 2.3), kind="particles",
        alt="Three boxes between two plates with a battery and a lamp. NaCl(s): the ions stand in rows, and the lamp is dark. NaCl(l): the ions lie in disorder, with arrows, and the lamp shines. "
            "NaCl(aq): a few ions with arrows among many water molecules, and the lamp shines. Plus ions go to the minus plate, minus ions to the plus plate.")
def solid_melt_solution(c):
    page(c, FULL, 2.3)
    for k, state in enumerate(("s", "l", "aq")):
        x = 0.25 + 4.65 * k
        c.path([(x, BASE), (x + W, BASE), (x + W, BASE + HIGH), (x, BASE + HIGH)], closed=True, color=None, fill=tint("#7FB7E6", 0.86) if k == 2 else "#F3F4F6", layer=FILL)
        c.segment((x, BASE), (x + W, BASE), color="muted", width=0.8)
        circuit(c, x, k > 0)
        if k == 0:
            for i in range(4):
                for j in range(6):
                    plus = (i + j) % 2 == 0
                    ion(c, x + 0.42 + 0.572 * j, BASE + 0.32 + 0.572 * i, plus, 0.2 if plus else 0.29)
        elif k == 1:
            assert sum(q[2] for q in MELT) == 6
            assert all(math.dist(a[:2], b[:2]) > (0.2 if a[2] else 0.29) + (0.2 if b[2] else 0.29) for a in MELT for b in MELT if a != b)
            walk(c, [(x + u, BASE + v) for u, v, _ in MELT], lambda i: MELT[i][2], lambda i: 0.2 if MELT[i][2] else 0.29)
        else:
            radii = [0.45, 0.45, 0.36, 0.36] + [0.24] * 12
            spots = spread(radii, 2, x, avoid=0.0)
            for i, p in enumerate(spots[4:]):
                molecule(c, *p, 77 * i)
            walk(c, spots[:4], lambda i: i > 1, lambda i: 0.29 if i < 2 else 0.2)
        c.label((x + W / 2, 0.62), rf"\mathrm{{NaCl({state})}}", pos="center")
        c.text((x + W / 2, 0.18), STRUT + ("a dry crystal", "a melt", "in water")[k], color="mutedtext", size="footnotesize")
