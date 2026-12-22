"""P1, Chapter 9, fig:bon-count-six-neighbours. An ion in the crystal of salt, its six neighbours and the next two shells."""

import itertools
import math

import numpy as np
from _p1_09 import NEAR, PULL, PUSH, anion, cation, tint

from chb.figlib import FULL, figure

TURN, TILT = math.radians(24), math.radians(17)


def seen(p):
    """A point of the crystal on the page: (right, up, toward the reader)."""
    x, y, z = p
    u, w = x * math.cos(TURN) + z * math.sin(TURN), z * math.cos(TURN) - x * math.sin(TURN)
    return u, y * math.cos(TILT) - w * math.sin(TILT), y * math.sin(TILT) + w * math.cos(TILT)


@figure("p1-09-count-six-neighbours", size=(FULL, 3.3), kind="crystal",
        alt="A cube of 27 ions of the salt crystal, seen from the side. The sodium ion in the middle and the six "
            "chloride ions around it, left, right, above, below, in front and behind, have strong colours and lines to "
            "the middle. The other twenty ions are pale. A list beside the cube: 6 chloride ions at 282 pm, 12 sodium "
            "ions at 399 pm, 8 chloride ions at 488 pm.")
def count_six_neighbours(c):
    k = 2.05
    parts = []
    for p in itertools.product((-1, 0, 1), repeat=3):
        x, y, z = seen(p)
        parts.append((z, "ion", (k * x, k * y, p)))
        if sum(map(abs, p)) == 1:
            parts.append((z / 2, "bond", k * np.array((x, y))))
    for a, b in itertools.combinations(itertools.product((-1, 0, 1), repeat=3), 2):
        if sum(abs(i - j) for i, j in zip(a, b, strict=True)) == 1 and (0, 0, 0) not in (a, b):
            u, v = np.array(seen(a)), np.array(seen(b))
            parts.append((-9, "edge", (k * u[:2], k * v[:2])))
    for _, kind, what in sorted(parts, key=lambda t: t[0]):
        if kind == "edge":
            c.segment(*what, color="light", width=0.9)
        elif kind == "bond":
            far = float(np.linalg.norm(what))
            if far > 1.02:
                c.segment(what * 0.42 / far, what * (1 - 0.56 / far), color=PULL, width=2.4)
        else:
            x, y, p = what
            q = sum(map(abs, p))
            if q > 1:
                c.circle((x, y), 0.42 if q % 2 else 0.28, fill=tint("#5DB77D" if q % 2 else "#B190FE", 0.7), color="muted", width=0.5)
            elif q:
                anion(c, x, y, r=0.56)
            else:
                cation(c, x, y, r=0.42)
    x0 = 4.7
    c.label((x0, 2.3), r"\text{Around one }\mathrm{Na^+}", pos="right", gap=0)
    for i, (n, root, words, colour) in enumerate(((6, 1, "pull", PULL), (12, 2, "push", PUSH), (8, 3, "pull", PULL))):
        y = 1.2 - 1.25 * i
        (cation if root == 2 else anion)(c, x0 + 1.25, y, r=0.38 if root == 2 else 0.5, size="footnotesize")
        c.text((x0 + 0.55, y), f"{n}", pos="left", gap=0)
        c.text((x0 + 2.0, y), f"at {NEAR * math.sqrt(root):.0f} pm,", pos="right", gap=0)
        c.text((x0 + 3.95, y), words, pos="right", gap=0, color=colour)
