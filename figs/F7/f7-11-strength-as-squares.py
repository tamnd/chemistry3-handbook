"""F7, Chapter 11, fig:oct-squares. The squares of the values of the five orbitals at the six places."""

import math

from _f7_11 import FIVE, NAME, SIX, SIX_NAMES, WARM, WARM_EDGE, d_cloud, fraction, page, paint, square, strength, value

from chb.figlib import WIDE, figure


@figure("f7-11-strength-as-squares", size=(WIDE, 2.8), kind="drawing",
        alt="A table with a column for each of the six ligands and a row for each of the five orbitals. In the row z squared stand 1, 1 and four times one quarter, with the sum 3. In the row x squared minus y squared stand 0, 0 and four times three quarters, with the sum 3. The rows xy, xz and yz have zeros. Each column has the sum 1.")
def table(c):
    page(c, WIDE, 2.8)
    first, w, top = 3.3, 1.05, 6.6
    for k, word in enumerate(SIX_NAMES):
        c.label((first + w * k, top), word, pos="center", size="small")
        q = sum(value(n, SIX[k]) ** 2 for n in FIVE)
        c.text((first + w * k, 0.45), f"{q:.0f}")
    c.segment((0.2, 6.25), (10.6, 6.25), width=0.8)
    c.segment((0.2, 0.9), (10.6, 0.9), width=0.8)
    c.text((10.0, top), "sum", size="small")
    c.text((1.4, 0.45), "sum", size="small")
    for j, n in enumerate(FIVE[::-1]):
        y = 5.6 - 1.02 * j
        paint(d_cloud(c, (28, 20, 0.42, (0.7, y)), n, 1.0, size=None))
        c.label((1.9, y), NAME[n], pos="center", size="small")
        for k, p in enumerate(SIX):
            q = value(n, p) ** 2
            h = 0.42 * math.sqrt(q)
            at = (first + w * k, y)
            if q > 1e-9:
                square(c, (at[0] - h, y - h), (at[0] + h, y + h), fill=WARM, color=WARM_EDGE, width=0.9)
                c.label(at if q > 0.5 else (at[0] + 0.38, y), fraction(q), pos="center", size="small")
            else:
                c.text(at, "0", size="small", color="mutedtext")
        c.text((10.0, y), f"{strength(n, SIX):.0f}")
