"""S15, Chapter 4, fig:kar-no-half-step. The shares of carbon as dots, with the empty places halfway between two lines."""

from _s15 import MARK, STRUT, page
from _s15_04 import SHARE

from chb.figlib import FULL, figure

ROWS = ("carbon monoxide", "carbon dioxide", "ethylene", "propylene", "acetic acid", "acetic anhydride", "ethanol", "diethyl ether")
SAID = {"ethanol": "alcohol", "diethyl ether": "ether"}
assert not [g for g in ROWS if SHARE[g]["C"] % 12]


@figure("s15-04-no-half-step", size=(0.95 * FULL, 2.6), kind="graph",
        alt="A graph with eight compounds from the left to the right and the share of carbon from 0 to 48. The dots are at 12, 12, 24, 36, 24, 48, 24 and 48, on full lines. Dashed lines at 6, 18, 30 and 42 have no dot.")
def dots(c):
    page(c, 0.95 * FULL, 2.6)
    x0, y0, k, step = 1.05, 1.5, 0.093, 1.44
    x1 = x0 + 8 * step
    for t in range(0, 49, 6):
        half = t % 12 == 6
        c.segment((x0, y0 + k * t), (x1, y0 + k * t), color="muted", width=0.5, dash="dashed" if half else "solid")
        if not half:
            c.text((x0 - 0.15, y0 + k * t), str(t), pos="left")
    for t in (6, 18, 30, 42):
        c.text((x0 - 0.15, y0 + k * t), str(t), pos="left", color="mutedtext")
    c.text((x0, y0 + k * 48 + 0.4), "carbon in one molecule", pos="right")
    for i, g in enumerate(ROWS):
        x = x0 + step * (i + 0.5)
        c.circle((x, y0 + k * SHARE[g]["C"]), 0.13, color=MARK, fill=MARK, width=0.5)
        for j, w in enumerate(SAID.get(g, g).split()):
            c.text((x, y0 - 0.4 - 0.42 * j), STRUT + w)
