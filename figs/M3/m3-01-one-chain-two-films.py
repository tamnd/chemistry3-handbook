"""M3, Chapter 1, Section 4. Polyethylene in a bucket and in a fibre."""

# names
import math
import random

from _m3 import LINE, POLYMER, page, rect, says, soft, words
from _m3_01 import turned

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 2.75


@figure("m3-01-one-chain-two-films", size=(FULL, H), kind="particles",
        alt="Two fields with green chains. On the left they lie in a tangle, and some are folded into blocks. On the right they all run along the thread. Below, bars of strength: 37 megapascals for the bucket and 2300 to 3500 for the fibre.")
def draw(c):
    page(c, FULL, H)
    r = random.Random(5)
    for x0, name in ((0.3, "in a bucket: a tangle with folded blocks"), (7.0, "in a fibre: along the thread")):
        words(c, x0 + 3.05, 6.62, rf"\textbf{{{name}}}")
        rect(c, x0, 3.2, x0 + 6.1, 6.3, colour=LINE, width=1.0, fill="#F7FDF9", layer=BACK)
    for bx, by, turn in ((1.4, 5.3, 25), (3.6, 4.25, -35), (5.2, 5.45, 70)):
        p = turned(bx, by, turn)
        path = []
        for i in range(7):
            u = -0.6 + 0.2 * i
            path += [p(u, -0.42), p(u, 0.42)] if i % 2 == 0 else [p(u, 0.42), p(u, -0.42)]
        c.path(soft(path, times=2), color=POLYMER, width=1.3)
    for k in range(9):
        x, y, a = 0.6 + r.random() * 5.5, 3.5 + r.random() * 2.5, r.uniform(0, 360)
        path = [(x, y)]
        for _ in range(26):
            a += r.uniform(-75, 75)
            u, v = path[-1][0] + 0.36 * math.cos(math.radians(a)), path[-1][1] + 0.36 * math.sin(math.radians(a))
            if not 0.42 < u < 6.28 or not 3.32 < v < 6.18:
                a += 180
                u, v = path[-1]
            path.append((u, v))
        c.path(soft(path), color=tint(POLYMER, 0.15 + 0.06 * (k % 5)), width=1.0, layer=FILL)
    for k in range(17):
        y, f = 3.36 + 0.174 * k, r.uniform(0, 6)
        x0, x1 = 7.0 + (r.random() if k % 4 == 1 else 0), 13.1 - (r.random() if k % 5 == 2 else 0)
        c.path([(x0 + (x1 - x0) * i / 60, y + 0.025 * math.sin(f + 0.35 * i)) for i in range(61)], color=tint(POLYMER, 0.08 * (k % 4)), width=1.3)
    X0, scale = 3.0, 8.6 / 3500
    c.segment((X0, 0.95), (X0, 2.85), color=LINE, width=1.0)
    words(c, X0 - 0.1, 2.4, "bucket", pos="left", gap=1)
    words(c, X0 - 0.1, 1.45, "fibre", pos="left", gap=1)
    rect(c, X0, 2.15, X0 + 37 * scale, 2.65, colour=POLYMER, width=0.7, fill=tint(POLYMER, 0.4))
    words(c, X0 + 37 * scale + 0.1, 2.4, "37 MPa", pos="right", gap=1)
    rect(c, X0, 1.2, X0 + 2300 * scale, 1.7, colour=POLYMER, width=0.7, fill=tint(POLYMER, 0.4))
    rect(c, X0 + 2300 * scale, 1.2, X0 + 3500 * scale, 1.7, colour=POLYMER, width=0.7, fill=tint(POLYMER, 0.8))
    words(c, X0 + 2300 * scale / 2, 1.45, "2300")
    words(c, X0 + 2900 * scale, 1.45, "to 3500 MPa")
    says(c, 13.35, 0.3, "drawn; bars: tensile strength, to one scale")
