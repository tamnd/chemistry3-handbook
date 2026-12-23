"""E1, Chapter 9, fig:scl-inside. What sits in a slow drain."""

import math

from _e1 import page
from _e1_09b import FATC, SCUM, basin, bend, full, hairs, pipe

from chb.figlib import FILL, FULL, figure, tint


@figure("e1-09-drain-from-inside", size=(FULL, 2.7), kind="drawing",
        alt="A basin and its bent pipe, cut open. Below the drain hangs a tangle of hair. The walls of the pipe have a pale layer of fat. "
            "Grey lumps of soap with calcium lie in the hair and in the bend. Water stands in the basin.")
def inside(c):
    page(c, FULL, 2.7)
    x, y, r, wide = 3.0, 5.2, 1.0, 1.1
    pts, low = bend(x, y, r, 2.6, 1.2)
    pipe(c, pts, wide, full(pts, low, x, r, 0.24))
    basin(c, x, y, 4.6, 1.3, wide, 0.75)
    c.path([(x, y), (x, low + 0.02)], color=tint("#0284C7", 0.75), width=28.35 * (wide - 0.12), layer=FILL)
    for s in (-1, 1):
        a = x + s * (wide / 2 - 0.06)
        c.path([(a, y - 0.1), *((a - s * (0.17 + 0.05 * math.sin(3 * k)), y - 0.25 - 0.22 * k) for k in range(11)), (a, low - 0.05)], closed=True, color=FATC, width=0.6,
               fill=tint(FATC, 0.6), layer=FILL)
    hairs(c, (x, y - 0.55), 0.95, 11, 0.8)
    hairs(c, (x + 0.02, y - 1.05), 0.8, 8, 0.7)
    for px, py, q in ((x - 0.15, y - 0.75, 0.11), (x + 0.18, y - 1.0, 0.13), (x - 0.05, y - 1.25, 0.1), (x + 0.75, low - 0.95, 0.15), (x + 1.1, low - 0.98, 0.17), (x + 1.4, low - 0.86, 0.12)):
        c.circle((px, py), q, color=SCUM, width=0.7, fill=tint(SCUM, 0.5))
    for p, h, words in (((x + 1.7, y + 0.6), 5.8, "water that waits"), ((x + 0.4, y - 0.6), 4.55, "hair: a net that holds the rest"), ((x + 0.42, y - 1.9), 3.45, "fat, soft in hot water and stiff in cold"),
                        ((x + 1.5, low - 0.9), 0.75, "soap that met calcium: grey crumbs")):
        c.segment(p, (7.0, h), color="muted", width=0.7)
        c.text((7.1, h), words, pos="right", gap=0)
