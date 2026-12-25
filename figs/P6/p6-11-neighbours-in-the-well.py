"""P6, Chapter 11, fig:rdf-in-the-well. A slice of the liquid with the end of the valley with straight walls."""

from _p6_11 import (ATOMS, BACK, ENERGY, FILL, GREY, MANY, NARROW, SIDE, STORE, WAY, combinations, dist, hypot, page, rect, tint,
                    words)

from chb.figlib import figure


@figure("p6-11-neighbours-in-the-well", size=(NARROW, 3.1), kind="particles",
        alt="Balls of argon in a slice, close to each other and in no rows. One in the middle is red. A circle around it has "
            "the radius 0.522 nanometre. The balls whose middle is inside the circle are darker.")
def fig(c):
    page(c, NARROW, 3.1)
    p, side = ATOMS["liquid-100"], SIDE["liquid-100"]
    best = None
    for i, a in enumerate(p):
        flat = [tuple(v - w - side * round((v - w) / side) for v, w in zip(b, a)) for j, b in enumerate(p) if j != i]
        s = [q for q in flat if abs(q[2]) < 0.14]
        n = sum(hypot(q[0], q[1]) < 0.522 and hypot(*q) < 0.522 for q in s)
        m = min(dist(u[:2], v[:2]) for u, v in combinations(s + [(0, 0, 0)], 2))
        if n >= 5 and (best is None or m > best[0]):
            best = (m, i, s)
    m, i, s = best
    print("nearest in the plane", m, "atom", i)
    k, x0, y0 = 2.75, 4.3, 3.9
    rect(c, 0.6, 0.35, 8.0, 7.5, color=GREY, width=1.0, fill=STORE, k=0.96, layer=BACK)
    for q in s + [(0, 0, 0)]:
        x, y, r = x0 + k * q[0], y0 + k * q[1], 0.17 * k
        if 0.6 + r < x < 8.0 - r and 0.35 + r < y < 7.5 - r:
            d = hypot(*q)
            color = ENERGY if d == 0 else WAY
            c.circle((x, y), r, color=color, width=0.9, fill=tint(color, 0.35 if d < 0.522 else 0.82), layer=FILL)
    c.circle((x0, y0), 0.522 * k, color=MANY, width=1.8, dash="dashed")
    words(c, 8.3, 5.8, "the ring: 0.522 nm", pos="right", color=MANY)
    words(c, 8.3, 4.6, "inside: 93 K", pos="right")
    words(c, 8.3, 4.0, "for each neighbour", pos="right")
    words(c, 8.3, 2.8, "outside: nothing", pos="right")
    c.segment((8.4, 0.8), (8.4 + 0.5 * k, 0.8), width=1.6)
    words(c, 8.4 + 0.25 * k, 1.2, "0.5 nm")
