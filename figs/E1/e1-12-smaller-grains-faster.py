"""E1, Chapter 12, fig:pil-grains. The mass that is left of a lump, of crumbs and of powder, when each side loses 0.1 mm in a minute."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, STRUT, block, hashed, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SPEED = 0.1                                                    # mm in a minute from each side, invented
SIZES = {"powder, 0.1 mm": 0.1, "crumbs, 1 mm": 1.0, "one lump, 1 cm": 10.0}
GONE = {k: a / 2 / SPEED for k, a in SIZES.items()}            # minutes
assert [round(t, 2) for t in GONE.values()] == [0.5, 5, 50]


def left(t, gone):
    """The share of a cube that is left at the time t: its edge shrinks evenly."""
    return max(0.0, 1 - t / gone) ** 3


@figure("e1-12-smaller-grains-faster", size=(FULL, 2.35), kind="graph",
        alt="Left: one lump, some crumbs and a heap of powder. Right: a graph of the share that is not yet dissolved against the time on an axis with steps of "
            "ten. The powder is gone after half a minute, the crumbs after five minutes and the lump after fifty.")
def smaller(c):
    page(c, FULL, 2.35)
    f = ph.Frame(c, (-1.3, 2), (0, 100), box=(5.0, 1.15, 12.9, 5.2))
    f.axes("", "", "", "", xticks=(-1, 0, 1, 2), xticklabels=("0.1", "1", "10", "100"), yticks=(0, 50, 100), over=(0.15, 0.2))
    c.text((12.9, 0.35), "time (minutes)", pos="left", gap=0)
    c.text((5.1, 5.55), "not yet dissolved (percent)", pos="right", gap=0)
    for (name, gone), dash, at in zip(GONE.items(), ("solid", "dashed", "solid"), (0.33, 0.33, 0.33), strict=True):
        xs = np.linspace(-1.3, np.log10(gone), 160)
        ys = [100 * left(10 ** u, gone) for u in xs]
        c.path(f.pts(xs, ys), color=ACTIVE, width=1.7, dash=dash)
        q = f(np.log10(gone * (1 - at ** (1 / 3))), 100 * at)
        short = name.split(",")[0].replace("one ", "")
        c.text((q[0], q[1]), short, pos="right", halo=True, gap=5)
    y0 = 1.15
    block(c, 0.35, 3.85, 1.65, 5.15, color="ink", width=0.8, fill=tint(ACTIVE, 0.45))
    for i in range(6):
        for j in range(3):
            a, b = 0.3 + 0.24 * i + 0.05 * hashed(i, j), 2.45 + 0.25 * j + 0.04 * hashed(i, j, 3)
            block(c, a, b, a + 0.17, b + 0.17, color="ink", width=0.5, fill=tint(ACTIVE, 0.45))
    for n in range(260):
        a, b = 0.15 + 1.75 * hashed(n, 1), 0.0
        top = 0.62 * (1 - abs(a - 1.02) / 0.95)
        b = y0 + 0.05 + top * hashed(n, 2)
        c.circle((a, b), 0.022, color=None, fill=ACTIVE, n=8)
    for y, t, u in ((4.7, "one lump", "edge 1 cm"), (2.95, "crumbs", "edge 1 mm"), (1.6, "powder", "edge 0.1 mm")):
        c.text((2.15, y), STRUT + t, pos="right", gap=0)
        c.text((2.15, y - 0.42), STRUT + u, pos="right", gap=0, color="mutedtext")
