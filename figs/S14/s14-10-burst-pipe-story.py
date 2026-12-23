"""S14, Chapter 10, fig:ice-burst-pipe-story. A full, closed pipe in three pictures: before the frost, in it, and after it."""

import math

from _s14 import PUSH, page
from _s14_10 import ICE, ICE_FILL, WET

from chb.figlib import FILL, FULL, figure, tint

IRON = "#6B7280"


def pipe(c, x0, x1, y, r, fill, line, crack=False):
    c.polygon([(x0, y - r), (x1, y - r), (x1, y + r), (x0, y + r)], fill=fill, color=line, width=0.7, layer=FILL)
    for s in (1, -1):
        c.polygon([(x0, y + s * r), (x1, y + s * r), (x1, y + s * (r + 0.2)), (x0, y + s * (r + 0.2))], fill=tint(IRON, 0.35), width=0.9)
    for x in (x0, x1):
        u = 0.22 if x == x1 else -0.22
        c.polygon([(x, y - r - 0.32), (x + u, y - r - 0.32), (x + u, y + r + 0.32), (x, y + r + 0.32)], fill=tint(IRON, 0.2), width=0.9)
    if crack:
        m = (x0 + x1) / 2
        c.path([(m - 0.16, y - r + 0.03), (m - 0.05, y - r - 0.1), (m - 0.14, y - r - 0.23), (m + 0.1, y - r - 0.23), (m + 0.16, y - r - 0.1), (m + 0.12, y - r + 0.03)], closed=True,
               fill=fill, color=line, width=0.8)


@figure("s14-10-burst-pipe-story", size=(FULL, 2.2), kind="drawing",
        alt="A pipe between two closed ends, three times. First it is full of water. In the frost it is full of ice, arrows press outward and the lower wall has a crack. Later the ice "
            "has melted and water runs out of the crack.")
def story(c):
    page(c, FULL, 2.2)
    y, r = 3.0, 0.62
    for k, (head, foot) in enumerate((("before the frost", "full and closed"), ("in the frost", "ice presses, the wall gives way"), ("when it melts", "the water runs out"))):
        x0 = 0.55 + 4.42 * k
        x1 = x0 + 3.5
        m = (x0 + x1) / 2
        ice = k == 1
        pipe(c, x0, x1, y, r, ICE_FILL if ice else tint(WET, 0.75), ICE if ice else WET, crack=k > 0)
        c.text((m, y), ("water", "ice", "water")[k], size="small")
        c.text((m, 5.1), head, size="small")
        c.text((m, 0.45), foot, size="footnotesize")
        if ice:
            for x in (x0 + 0.6, x1 - 0.6):
                for s in (1, -1):
                    c.arrow((x, y + s * 0.12), (x, y + s * (r - 0.02)), color=PUSH, width=1.6)
        if k == 2:
            c.path([(m - 0.06, y - r - 0.23), (m - 0.02, y - r - 0.9), (m - 0.05, 1.0), (m + 0.12, 1.0), (m + 0.1, y - r - 0.9), (m + 0.07, y - r - 0.23)], closed=True, fill=tint(WET, 0.6), color=WET, width=0.8)
            c.path([(m - 0.9 + 1.8 * t / 20, 0.86 + 0.14 * math.sin(math.pi * t / 20)) for t in range(21)], closed=True, fill=tint(WET, 0.6), color=WET, width=0.8)
