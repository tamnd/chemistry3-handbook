"""B1, Chapter 9, fig:inh-same-or-other. Twelve enzymes at little and at much substrate, with a brake on the same seat and on another seat."""

import numpy as np
from _b1 import page
from _b1_08 import dot, grid, line, pane, say, scatter, small
from _b1_09 import BRAKE, FREE, other, rod, same, seats
from chb.figlib import FULL, figure

LITTLE, MUCH, R = 1, 25, 0.33


@figure("b1-09-same-seat-other-seat", size=(FULL, 3.6), kind="particles",
        alt="Four boxes with twelve enzymes each. Top row, brake on the same seat: at little substrate 8 pockets hold a brake and 2 a substrate, at much substrate 2 hold a brake and 10 a substrate. Bottom row, brake on another seat: 6 of the 12 enzymes "
            "carry a brake at the back in both boxes, and at much substrate all pockets are full. At the right the curve of each row with two dots.")
def draw(c):
    page(c, FULL, 3.6)
    w, h = 4.0, 3.6
    for row in range(2):
        y = 4.72 - 4.18 * row
        for col, s in enumerate((LITTLE, MUCH)):
            x = 0.2 + 4.25 * col
            rng = np.random.default_rng(31 + 2 * row + col)
            pane(c, x, y, w, h)
            spots = grid(12, x + 0.05, y + 0.05, x + w - 0.05, y + h - 0.05, 4, 8 + row, 0.08)
            order = rng.permutation(12)
            if row == 0:
                i = 4
                full, held = round(12 * same(s, i)), round(12 * i / (1 + i + s))
                assert (full, held) == ((2, 8), (10, 2))[col]
                what = {k: "S" for k in order[:full]} | {k: "I" for k in order[full:full + held]}
                for k, (a, b) in enumerate(spots):
                    seats(c, a, b, R, float(rng.uniform(0, 360)), what.get(k), k=0.45 if what.get(k) == "S" else 0.82)
            else:
                full, held = round(12 * same(s)), 6
                assert full == (6, 12)[col] and round(12 * (1 - other(1e9, 1))) == held
                has = set(order[:6])
                inside = set(range(12)) if col else set(order[:3]) | set(order[6:9])
                assert len(inside) == full
                for k, (a, b) in enumerate(spots):
                    seats(c, a, b, R, float(rng.uniform(0, 360)), "S" if k in inside else None, k in has, k=0.45 if k in inside and k not in has else 0.82)
            for a, b in scatter((3, 16)[col], x + 0.15, y + 0.15, x + w - 0.15, y + h - 0.15, 0.24, 50 + 2 * row + col, [(a, b, R + 0.16) for a, b in spots]):
                rod(c, a, b, 0.8 * R, "S", float(rng.uniform(0, 180)))
            if row == 0:
                say(c, (x + w / 2, y + h), ("little substrate", "much substrate")[col], "above", gap=3)
        x1, y1, a1, b1 = 9.35, y + 0.75, 3.7, 1.95
        at = small(c, x1, y1, a1, b1, (0, 30), (0, 1.05))
        law, amount = (same, 4) if row == 0 else (other, 1)
        line(c, at, same, 0, 30, FREE, 1.4, "dashed", power=2)
        line(c, at, lambda s, f=law, q=amount: f(s, q), 0, 30, BRAKE, 2.2, power=2)
        for s in (LITTLE, MUCH):
            dot(c, at(s, law(s, amount)), "ink", 0.1)
        say(c, (x1, y1 + b1 + 0.1), "rate", 20, "mutedtext", gap=2)
        say(c, (x1 + a1, y1), "substrate", 240, "mutedtext", gap=4)
        say(c, (x1 + a1 / 2, y + h - 0.12), ("brake on the same seat", "brake on another seat")[row], "center", BRAKE)
