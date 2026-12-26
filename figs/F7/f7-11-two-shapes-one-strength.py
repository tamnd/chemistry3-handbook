"""F7, Chapter 11, fig:oct-one-strength. The share of each ligand in the strength of the two orbitals."""

import math

from _f7_11 import NAME, SIX, SIX_NAMES, WARM, WARM_EDGE, ball, d_cloud, edges, fraction, page, paint, spot3, square, sticks, value

from chb.figlib import FULL, figure


@figure("f7-11-two-shapes-one-strength", size=(FULL, 3.1), kind="orbital",
        alt="Left: the orbital z squared among six balls. The two balls on its long axis are large with the share 1, and the four others are small with the share one quarter. Right: the orbital x squared minus y squared. Four balls have the share three quarters, and the two on the upright axis have nothing. Below each picture a bar of these shares is 3 units long.")
def two(c):
    page(c, FULL, 3.1)
    for k, n in enumerate(("z2", "x2")):
        v = (28, 20, 1.75, (3.3 + 6.86 * k, 4.95))
        share = [value(n, p) ** 2 for p in SIX]
        parts = edges(c, v) + sticks(c, v, metal=False) + d_cloud(c, v, n, 0.72 if n == "z2" else 0.64)
        for p, q in zip(SIX, share, strict=True):
            r = 0.27 * math.sqrt(q)
            parts += ball(c, v, p, r, word=fraction(q) if q > 0.5 else "") if q > 1e-9 else ball(c, v, p, 0.06, fill="white", edge="#94A3B8")
            if 1e-9 < q < 0.5:
                a, z = spot3(p, v)
                o = spot3((0, 0, 0), v)[0]
                d = math.dist(a, o)
                at = (a[0] + 0.45 * (a[0] - o[0]) / d, a[1] + 0.45 * (a[1] - o[1]) / d)
                parts.append((z, lambda at=at, q=q: c.label(at, fraction(q), pos="center", size="small")))
        paint(parts)
        x, y, unit = 1.1 + 6.86 * k, 1.05, 1.5
        for q, word in zip(share, SIX_NAMES, strict=True):
            if q > 1e-9:
                square(c, (x, y), (x + unit * q, y + 0.6), fill=WARM, color=WARM_EDGE, width=0.9)
                if q > 0.5:
                    c.label((x + unit * q / 2, y + 0.3), word, pos="center", size="footnotesize")
                x += unit * q
        if n == "z2":
            c.label((x - 0.75, y + 0.88), r"x,\, -x,\, y,\, -y", pos="center", size="footnotesize")
        for j in range(4):
            a = 1.1 + 6.86 * k + unit * j
            c.segment((a, 0.85), (a, 0.98), color="muted", width=0.8)
            c.text((a, 0.6), str(j), size="small")
        c.label((0.45 + 6.86 * k, y + 0.3), "s", pos="center", size="small")
        c.label((v[3][0], 2.2), NAME[n], pos="center")
