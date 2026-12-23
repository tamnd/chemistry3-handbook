"""S13, Chapter 4, fig:iso-neon-first-two-lines. The curves on the photograph of 1912, drawn from the description in refs/aston1922.yaml.

In that apparatus each mass gave a curve. At one place on the plate the height is as 1 over the root of the mass."""

import math

from _s13 import page
from _s13_04 import HEAVY, LIGHT

from chb.figlib import FILL, FULL, figure

LINES = ((4, "helium", 0.9), (20, "neon", 2.4), (22, "22: what is this?", 0.8), (40, "argon", 1.1))


@figure("s13-04-neon-first-two-lines", size=(FULL, 2.7), kind="drawing",
        alt="A dark photographic plate with four bright curves that start near one corner. From top to bottom they belong to helium with 4, neon "
            "with 20, which is strong, a weak curve close under it with 22 and the words what is this, and argon with 40.")
def plate(c):
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 1.4, 9.0, 0.6, 6.3
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.0, fill="#1F2328", layer=FILL)
    a, b = x0 + 0.4, y0 + 0.3
    for m, name, w in LINES:
        k = 5.7 / math.sqrt(m)
        pts = [(a + t, b + k * math.sqrt(t)) for t in (0.4 + 0.06 * j for j in range(112)) if k * math.sqrt(t) < 5.1]
        ink = "#E5E7EB"
        c.path(pts, color=ink, width=w)
        if m == 4:
            c.text((pts[-1][0] + 0.2, pts[-1][1] - 0.2), "4: helium", pos="right", gap=0, color=ink)
            continue
        y = pts[-1][1] - (0.2 if m == 22 else -0.16 if m == 20 else 0)
        c.text((x1 + 0.15, y), name if m == 22 else f"{m}: {name}", pos="right", gap=0, color=HEAVY if m == 22 else LIGHT if m == 20 else "ink")
