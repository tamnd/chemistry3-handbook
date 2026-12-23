"""B1, Chapter 3, fig:ami-three-views. Glycine: crystals in a dish, one molecule in space, the formula with the shares of its charges."""

import math

import numpy as np
from _b1 import GROUPS, badge, page
from _b1_03 import amino, balls
from _b1_03_space import solid
from _b1_numbers import FREE, with_proton

from chb.figlib import FULL, figure


def crystal(c, x, y, size, turn, rng):
    """One small colourless crystal: a slanted plate with a bright face and two darker sides."""
    a, b = size * rng.uniform(0.9, 1.4), size * rng.uniform(0.5, 0.8)
    u = np.array([math.cos(turn), math.sin(turn)])
    v = np.array([-math.sin(turn + 0.35), math.cos(turn + 0.35)])
    p = np.array([x, y])
    low = np.array([0.05, -0.07])
    face = [p - a * u - b * v, p + a * u - b * v, p + a * u + b * v, p - a * u + b * v]
    c.polygon([q + low for q in face], fill="#AEBCC9", color="#7C8C9B", width=0.5)
    c.polygon(face, fill="#F7FAFC", color="#7C8C9B", width=0.5)
    c.segment(p - 0.7 * a * u + 0.4 * b * v, p + 0.1 * a * u + 0.4 * b * v, color="#D5DEE6", width=0.7)


@figure("b1-03-three-views-glycine", size=(FULL, 1.95), kind="three-views",
        alt="Glycine in three views. Left, white crystals in a glass dish from above. Middle, a model of one molecule with ten balls: a "
            "nitrogen with three hydrogens and a plus, a carbon with two hydrogens, and a carbon with two oxygens and a minus. Right, the "
            "formula with NH3+ and COO-, and the shares at pH 7: 99.83 percent have the plus and 99.998 percent have the minus.")
def draw(c):
    page(c, FULL, 1.95)
    acid, base = FREE["Gly"]
    plus, minus = 100 * with_proton(7, base), 100 * (1 - with_proton(7, acid))
    assert f"{plus:.2f} {minus:.3f}" == "99.83 99.998"
    x, y = 2.2, 2.5
    c.circle((x, y), 1.85, n=96, fill="#DCE6EC", color="#8FA3B1", width=1.4)
    c.circle((x, y), 1.68, n=96, fill="#33475A", color="#8FA3B1", width=0.8)
    rng = np.random.default_rng(5)
    spots = []
    while len(spots) < 95:
        r, t = 1.4 * math.sqrt(rng.random()), 2 * math.pi * rng.random()
        spots.append((x + r * math.cos(t), y + r * math.sin(t)))
    for q in sorted(spots, key=lambda s: -s[1]):
        crystal(c, *q, rng.uniform(0.1, 0.18), rng.uniform(0, math.pi), rng)
    _, atoms, bonds = solid("Gly")
    at = balls(c, atoms, bonds, 6.75, 2.45, 12, 14, scale=0.78)
    badge(c, "plus", at[1][0] - 0.55, at[1][1] - 0.5, 0.2)
    badge(c, "minus", max(at[4][0], at[5][0]) + 0.12, (at[4][1] + at[5][1]) / 2 - 0.05, 0.2)
    amino(c, "Gly", 11.0, 2.75, b=0.72, arm=0.75, plain=True)
    c.text((9.75, 1.15), rf"{plus:.2f} \%", color=GROUPS["plus"])
    c.text((12.35, 1.15), rf"{minus:.3f} \%", color=GROUPS["minus"])
    c.text((11.05, 0.55), "at pH 7", color="mutedtext")
