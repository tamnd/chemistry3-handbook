"""A1, Chapter 1, fig:qst-check-how-many. Three spoons with the same share of dark grains, one in five: 10, 45 and 180 grains."""

import math

from _a1 import STRUT, page
from _a1_01 import disc, grain, pack

from chb.figlib import FULL, figure

SPOONS = (("A", 10, 2, 0.257), ("B", 45, 9, 0.1557), ("C", 180, 36, 0.0981))
R = 2.05
MASSES = [n * r ** 3 for _, n, _, r in SPOONS]
assert max(MASSES) < 1.02 * min(MASSES) and all(bad / n == 0.2 for _, n, bad, _ in SPOONS)


@figure("a1-01-check-how-many", size=(FULL, 2.25), aspect="auto", kind="particles",
        alt="Three spoons from above. A has 10 large grains, 2 of them dark. B has 45 smaller grains, 9 of them dark. C has 180 small grains, 36 of them dark.")
def spoons(c):
    page(c, FULL, 2.25)
    for k, (name, n, bad, r) in enumerate(SPOONS):
        x0, y0 = 2.25 + 4.48 * k, 3.4
        c.polygon([(x0 - 0.16, y0 - R), (x0 + 0.16, y0 - R), (x0 + 0.12, 0.68), (x0 - 0.12, 0.68)], fill="#D1D5DB", color="muted", width=0.8)
        c.circle((x0, y0), R + 0.1, n=80, fill="#F3F4F6", color="muted", width=1.4)
        spots = pack([r] * n, lambda x, y, q: math.hypot(x, y) + q <= R, disc(0, 0, R)[1], 5 + k, tries=1600000)
        assert len(spots) == n, (name, len(spots))
        for i, (x, y, q) in enumerate(spots):
            grain(c, x0 + x, y0 + y, q, i % 5 == 2, n=16)
        c.text((x0, 0.3), STRUT + name)
