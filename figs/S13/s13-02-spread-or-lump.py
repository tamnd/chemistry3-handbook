"""S13, Chapter 2, fig:foi-spread-or-lump. The same seven particles meet two atoms: the plus spread out, and the plus in one
small place. The ways on the right are computed; the centre pushes with k/r^2."""

from _s13 import ELECTRON, PROTON
from _s13_02 import BACKWAY, WAY, alpha, clip, cloud, way

from chb.figlib import BACK, FULL, figure, tint

START = (-1.2, -0.8, -0.4, 0.004, 0.4, 0.8, 1.2)      # cm from the middle; the middle one is aimed at the centre
NEAR = 0.035                                            # cm, where a head-on particle would turn
LINES = []
for p in START:
    points, turn = way(p / NEAR, 100.0)
    LINES.append(([(x * NEAR, y * NEAR) for x, y in points], turn))
assert sum(abs(t) > 90 for _, t in LINES) == 1 and max(abs(t) for _, t in LINES if abs(t) < 90) < 6


@figure("s13-02-spread-or-lump", size=(FULL, 1.95), panels=2, kind="drawing",
        alt="Two atoms of the same size, and seven alpha particles fly at each. Left, the plus is spread over the whole atom: all "
            "seven go through. Right, the plus is in one small place in the middle: six go through, and the one in the "
            "middle turns back.")
def spread_or_lump(a, b):
    for c in (a, b):
        c.view(-3.1, 3.1, -1.85, 1.85)
        c.circle((0, 0), 1.6, color="muted", width=0.6, fill=tint(PROTON, 0.8) if c is a else tint(ELECTRON, 0.92), layer=BACK)
        cloud(c, 0, 0, 1.5, 40, 3)
        for p in START:
            alpha(c, -2.85, p, 0.12)
    for p in START:
        a.arrow((-2.65, p), (2.9, p), color=WAY, width=0.9)
    for line, turn in LINES:
        back = abs(turn) > 90
        q = clip(line, -2.65, 2.9, -1.85, 1.85)
        b.path(q[:: max(1, len(q) // 40)] + [q[-1]], color=BACKWAY if back else WAY, width=1.5 if back else 0.9, arrow="->")
    b.circle((0, 0), 0.07, fill=PROTON, color="white", width=0.4)
    a.caption, b.caption = "plus spread out", "plus in one small place"
