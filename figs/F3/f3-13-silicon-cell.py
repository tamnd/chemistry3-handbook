"""F3, Chapter 13, fig:con-silicon-cell. A block of silicon, turned until its atoms fall into layers."""

import math

from _f3_13 import EDGE, FIXED, LAYER, READ, tint

from chb.figlib import FULL, figure
from chb.figlib.crystal import diamond, sites

N = 2                                     # cells along each edge of the block
BASE = [p for _, p in sites(diamond("Si")) if max(p) < 0.999]
assert len(BASE) == 8
ATOMS = [(x + i, y + j, z + k, (i, j, k) == (0, 0, 0)) for i in range(N) for j in range(N) for k in range(N) for x, y, z in BASE]
S = 2.35                                  # cm for one cell


def seen(p, turn, tilt):
    x, y, z = (S * (t - (N - 0.25) / 2) for t in p[:3])
    t, w = math.radians(turn), math.radians(tilt)
    u, d = x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)
    return u, z * math.cos(w) + d * math.sin(w), -d * math.cos(w) + z * math.sin(w)


COLUMNS = sorted({round(seen(p, 45, 0)[0], 6) for p in ATOMS})
assert all(abs((b - a) / S * EDGE - LAYER) < 0.01 for a, b in zip(COLUMNS, COLUMNS[1:], strict=False))


@figure("f3-13-silicon-cell", size=(FULL, 2.75), panels=2, kind="crystal",
        alt="Two pictures of one block of 64 silicon atoms. Eight of them are red and belong to one cell. Left: seen from any side, the "
            "atoms look like a cloud. Right: the block has been turned by a quarter of a right angle more, and all atoms stand in "
            "upright rows. The distance between two rows is 192 picometres.")
def silicon_cell(cs):
    for c, turn, tilt, words in zip(cs, (17, 45), (13, 0), ("seen from anywhere", "turned to 45°"), strict=True):
        for x, y, z, mine in sorted(ATOMS, key=lambda p: seen(p, turn, tilt)[2]):
            u, v, d = seen((x, y, z), turn, tilt)
            colour = FIXED if mine else READ
            c.circle((u, v), 0.16 + 0.01 * d, fill=tint(colour, 0.35), color=colour, width=0.7)
        c.view(-3.4, 3.4, -2.9, 2.75)
        c.caption = words
    c = cs[1]
    for u in COLUMNS:
        c.path([(u, -2.3), (u, 2.35)], color="muted", width=0.4)
    a, b = COLUMNS[-3], COLUMNS[-2]
    c.arrow((a - 0.5, -2.55), (a, -2.55), color=FIXED, width=0.8)
    c.arrow((b + 0.5, -2.55), (b, -2.55), color=FIXED, width=0.8)
    c.text((a - 0.6, -2.55), "192 pm", pos="left", gap=0, color=FIXED)
