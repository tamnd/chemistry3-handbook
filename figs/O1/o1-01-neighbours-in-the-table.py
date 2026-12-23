"""O1, Chapter 1, fig:car-neighbours. A part of the periodic table: what each neighbour of carbon does with atoms of its own kind."""

import numpy as np
from _o1_01 import CENTRE, STRUT, page, ray, zigzag

from chb.figlib import FULL, elements, figure, tint

COLOURS = "real"
CELLS = (("C", 6, "chains, rings, cages,", "and they last"), ("N", 7, "pairs only: the gas", r"$\mathrm{N_2}$ of the air"), ("O", 8, "pairs only: the gas", r"$\mathrm{O_2}$ of the air"),
         ("Si", 14, "a hard crystal; its", "chains with H burn"), ("P", 15, "groups of four, which", "burn, and red nets"), ("S", 16, "rings of eight,", "and they last"))


def net(c, at, pairs, colour, r=0.085, width=1.4):
    for a, b, *more in pairs:
        p, q = np.array(at[a]), np.array(at[b])
        n = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p))
        order = more[0] if more else 1
        for s in range(order):
            e = 0.055 * (2 * s - order + 1) * n
            c.segment(p + e, q + e, color="#374151", width=width if order == 1 else 1.0)
    for p in at:
        c.circle(p, r, n=24, fill=colour, color="#1E293B", width=0.6)


@figure("o1-01-neighbours-in-the-table", size=(FULL, 2.75), aspect="auto", kind="periodic-table",
        alt="Six cells of the periodic table. Carbon: chains, rings and cages, and they last. Nitrogen: pairs only, the gas N2. Oxygen: pairs only, the gas "
            "O2. Silicon: a hard crystal, and its chains with hydrogen burn. Phosphorus: groups of four, which burn, and red nets. Sulfur: rings "
            "of eight, and they last.")
def neighbours(c):
    page(c, FULL, 2.75)
    w, h = 4.4, 3.35
    for k, (sym, z, a, b) in enumerate(CELLS):
        x, y = 0.13 + w * (k % 3), 6.85 - h * (k // 3)
        lit = sym in ("C", "S")
        c.polygon([(x, y - h), (x + w, y - h), (x + w, y), (x, y)], fill=tint(CENTRE, 0.93) if lit else "white", color="muted", width=0.8)
        c.text((x + 0.42, y - 0.42), rf"\textbf{{\large {sym}}}")
        c.text((x + 0.42, y - 0.88), str(z), color="mutedtext")
        c.text((x + w / 2, y - 2.5), a if a.startswith("$") else STRUT + a)
        c.text((x + w / 2, y - 2.95), STRUT + b)
        m = (x + 2.5, y - 1.2)
        ball = elements.colour(sym)
        if sym == "C":
            at = zigzag((m[0] - 1.25, m[1] + 0.45), 6, 0.42)
            ring = [ray((m[0] - 0.65, m[1] - 0.35), 90 + 60 * j, 0.36) for j in range(6)]
            net(c, at, [(j, j + 1) for j in range(5)], ball)
            net(c, ring, [(j, (j + 1) % 6) for j in range(6)], ball)
            q = (m[0] + 0.62, m[1] - 0.33)
            cage = [ray(q, 90 + 120 * j, 0.42) for j in range(3)] + [ray(q, 30 + 120 * j, 0.42) for j in range(3)] + [q]
            net(c, cage, [(0, 3), (3, 2), (2, 5), (5, 1), (1, 4), (4, 0), (6, 0), (6, 1), (6, 2)], ball)
        elif sym in ("N", "O"):
            for dx, dy, deg in ((-0.75, 0.25, 20), (0.35, 0.45, 110), (0.95, -0.35, 60), (-0.3, -0.45, 150)):
                q = (m[0] + dx, m[1] + dy)
                net(c, [ray(q, deg, 0.2), ray(q, deg + 180, 0.2)], [(0, 1, 3 if sym == "N" else 2)], ball, r=0.1)
        elif sym == "Si":
            at, pairs = [], []
            for r, high in enumerate((0.0, 0.84, 1.26)):
                row = zigzag((m[0] - 1.1, m[1] - 0.72 + high), 7, 0.42, up=r % 2 == 0)
                at += row
                pairs += [(7 * r + j, 7 * r + j + 1) for j in range(6)]
            pairs += [(j, j + 7) for j in range(1, 7, 2)] + [(7 + j, 14 + j) for j in range(0, 7, 2)]
            net(c, at, pairs, ball)
        elif sym == "P":
            for dx, dy, deg in ((-0.6, 0.2, 0), (0.7, -0.1, 25)):
                q = (m[0] + dx, m[1] + dy)
                at = [ray(q, deg + 90 + 120 * j, 0.45) for j in range(3)] + [ray(q, deg + 60, 0.07)]
                net(c, at, [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)], ball, r=0.11)
        else:
            for dx, dy, deg in ((-0.55, 0.15, 0), (0.75, -0.05, 20)):
                q = (m[0] + dx, m[1] + dy)
                at = [ray(q, deg + 45 * j, 0.5) for j in range(8)]
                net(c, at, [(j, (j + 1) % 8) for j in range(8)], ball, r=0.1)
