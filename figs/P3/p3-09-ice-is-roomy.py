"""P3, Chapter 9, fig:ice-roomy. The net of ice seen along its channels, and the room of a mole of ice and of a mole of water."""

import math

from _p3_09 import HYDROGEN, ICE, OXYGEN, SOLID, LIQUID, WATER, page, rect, words

from chb.figlib import WIDE, figure


@figure("p3-09-ice-is-roomy", size=(WIDE, 2.7), aspect="auto", kind="crystal",
        alt="Left: rings of six oxygen atoms with a hydrogen atom on each line between them, and an open channel in the middle of each ring. Right: two columns, 19.65 cubic centimetres for a mole of ice and 18.02 for a mole of water.")
def roomy(c):
    page(c, WIDE, 2.7)
    a = 0.92
    s = math.sqrt(3) * a
    atoms = {}
    for col in range(4):
        for row in range(3):
            x0, y0 = 1.05 + s * (col + 0.5 * (row % 2)), 1.95 + 1.5 * a * row
            for k in range(6):
                w = math.radians(30 + 60 * k)
                p = (round(x0 + a * math.cos(w), 3), round(y0 + a * math.sin(w), 3))
                if p[0] < 6.9 and not any(math.dist(p, q) < 0.05 for q in atoms):
                    atoms[p] = 0
    n = 0
    for i, p in enumerate(atoms):
        for q in list(atoms)[i + 1:]:
            if abs(math.dist(p, q) - a) < 0.02:
                c.segment(p, q, color="muted", width=1.1)
                up, low = (p, q) if p[1] > q[1] else (q, p)
                giver, taker = (up, low) if abs(p[0] - q[0]) < 0.05 else ((p, q) if p[0] < q[0] else (q, p))       # upright lines from above, the others from the left: no oxygen gives more than two
                n += 1
                c.circle((giver[0] + 0.38 * (taker[0] - giver[0]), giver[1] + 0.38 * (taker[1] - giver[1])), 0.1, n=24, fill=HYDROGEN, color="ink", width=0.6)
    for p in atoms:
        c.circle(p, 0.19, n=36, fill=OXYGEN, color="ink", width=0.7)
    assert n > len(atoms)
    words(c, 3.4, 0.35, "ice: open channels", ICE)
    base, k = 1.0, 4.3 / 19.65
    for x, v, fill, col, name in ((8.3, 19.65, SOLID, ICE, "ice"), (9.9, 18.02, LIQUID, WATER, "water")):
        rect(c, x - 0.55, base, x + 0.55, base + k * v, fill, col, 1.2)
        words(c, x, base + k * v + 0.35, f"{v:.2f}", col)
        words(c, x, 0.6, name, col)
    words(c, 9.1, 6.35, "cm³ in one mole", "mutedtext")
    assert round(100 * (1 - 18.02 / 19.65)) == 8
