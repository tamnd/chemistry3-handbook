"""F4, Chapter 6, fig:dep-problem-chairs. A flat ring with three groups, and four chairs of which two show it."""

import numpy as np
from _f4_06 import bond, clear, draw_chair, group, page, polar

from chb.figlib import FULL, figure

FLAT = {0: ("up", "OH"), 2: ("down", "CH3"), 3: ("up", "Cl")}
# the chairs: which corners are high, and the groups at the corners with the clock from the back right
CHAIRS = (("A", 1, FLAT), ("B", 0, {0: ("up", "OH"), 4: ("down", "CH3"), 3: ("up", "Cl")}), ("C", 0, FLAT),
          ("D", 1, {0: ("up", "OH"), 2: ("up", "CH3"), 3: ("up", "Cl")}))


def same(groups):
    """Is this ring the flat one, turned in the page? The corners may be counted from any corner, but with the clock."""
    return any({(k + t) % 6: g for k, g in groups.items()} == FLAT for t in range(6))


@figure("f4-06-problem-chairs", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="A hexagon with OH on a full wedge at corner 1, CH3 on a broken wedge at corner 3 and Cl on a full wedge at corner 4, "
            "numbered with the clock. Four chairs A to D with the same three groups at three corners.")
def problem_chairs(c):
    assert [same(g) for _, _, g in CHAIRS] == [True, False, True, False]
    page(c, FULL, 3.0, low=0.6)
    o, r = np.array([2.3, 4.3]), 0.95
    ring = [o + polar(90 - 60 * k, r) for k in range(6)]
    c.path(ring, closed=True, width=1.0)
    for k in range(6):
        c.text(o + polar(90 - 60 * k, 0.66), str(k + 1), color="mutedtext")
        if k in FLAT:
            way, name = FLAT[k]
            q = ring[k] + polar(90 - 60 * k, 0.85)
            box = group(c, q, name, "right")
            bond(c, ring[k], q - clear(q, ring[k], box) * polar(90 - 60 * k), "w" if way == "up" else "h")
    for n, (name, high, groups) in enumerate(CHAIRS):
        x, y = 7.0 + 4.3 * (n % 2), 6.3 - 4.0 * (n // 2)
        draw_chair(c, (x, y), {k: {w: g} for k, (w, g) in groups.items()}, size=1.05, high=high, line=1.1)
        c.text((x - 1.95, y + 1.15), name)
