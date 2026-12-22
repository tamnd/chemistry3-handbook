"""F4, Chapter 6, fig:dep-flat-to-chair. Menthol from wedges on a hexagon to the chair, corner by corner."""

import numpy as np
from _f4_06 import bond, clear, draw_chair, group, page, polar, sides

from chb.figlib import FULL, figure

RING = (6, 5, 4, 3, 2, 7)                       # the atoms of the record at corners 1 to 6, with the clock on the page
NAMES = {8: "OH", 9: "CH(CH3)2", 1: "CH3"}
WAYS = [{w: NAMES[n] for w, n in two.items() if n} for two in sides("structures/menthol-1r2s5r.yaml", RING)]


@figure("f4-06-flat-to-chair", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="Menthol in three steps. A hexagon with wedges and the corners numbered 1 to 6 with the clock: OH, propan-2-yl and "
            "methyl at corners 1, 2 and 5. A list that says up or down for each. A chair with the same numbers and the three "
            "groups, all of them outward.")
def flat_to_chair(c):
    page(c, FULL, 1.8, low=0.0)
    o, r = np.array([2.9, 2.7]), 0.95
    ring = [o + polar(210 - 60 * k, r) for k in range(6)]
    c.path(ring, closed=True, width=1.0)
    for k, two in enumerate(WAYS):
        c.text(o + polar(210 - 60 * k, 0.66), str(k + 1), color="accent")
        for way, name in two.items():
            q = ring[k] + polar(210 - 60 * k, 0.85)
            box = group(c, q, name, "left" if k < 2 else "right")
            bond(c, ring[k], q - clear(q, ring[k], box) * polar(210 - 60 * k), "w" if way == "up" else "h")
    rows = [(k + 1, way) for k, two in enumerate(WAYS) for way in two]
    for n, (k, way) in enumerate(rows):
        c.text((5.85, 3.3 - 0.6 * n), f"{k}: {way}", color="accent")
    p = 0 if "down" in WAYS[0] else 1
    marks = {k: str(k + 1) for k in range(6)}
    draw_chair(c, (10.1, 2.7), {k: two for k, two in enumerate(WAYS) if two}, size=1.2, high=p, numbers=marks, turn=-13 if p == 0 else 13,
               line=1.1)
    for x, words in ((2.9, "read the wedges"), (5.85, "write up or down"), (10.1, "put them on a chair")):
        c.text((x, 0.4), words, color="mutedtext")
