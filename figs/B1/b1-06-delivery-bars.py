"""B1, Chapter 6, fig:hbn-delivery-bars. What 100 seats deliver at rest and in hard work."""

import math

from _b1 import STRUT, page
from _b1_06 import BLOOD, HILL, LUNG, MYO, P50, REST, STORE, WORK, load, words
from chb.figlib import FULL, figure, tint

H = 2.1
BEST = math.sqrt(LUNG * WORK)
KINDS = (("myoglobin", MYO, 1, STORE), ("best one seat", BEST, 1, "#86198F"), ("blood", P50, HILL, BLOOD))
GIVES = [[round(100 * (load(LUNG, h, n) - load(p, h, n))) for p in (REST, WORK)] for _, h, n, _ in KINDS]
assert GIVES == [[3, 8], [22, 38], [23, 65]]


@figure("b1-06-delivery-bars", size=(FULL, H), kind="graph",
        alt="Bars for what 100 seats deliver. Myoglobin: 3 at rest and 8 in hard work. The best carrier with one seat: 22 and 38. Blood: 23 and 65.")
def f(c):
    page(c, FULL, H)
    x0, k = 3.6, 0.125
    for i, ((name, _, _, colour), (rest, work)) in enumerate(zip(KINDS, GIVES, strict=True)):
        y = 4.3 - 1.45 * i
        words(c, (x0 - 0.2, y), name, "left", colour)
        for dy, v, fill, what in ((0.24, rest, tint(colour, 0.6), "at rest"), (-0.24, work, colour, "in hard work")):
            c.polygon([(x0, y + dy - 0.2), (x0 + k * v, y + dy - 0.2), (x0 + k * v, y + dy + 0.2), (x0, y + dy + 0.2)], fill=fill, color=colour, width=0.7)
            c.text((x0 + k * v, y + dy), STRUT + (f"{v} {what}" if i == 0 else str(v)), pos="right", gap=4, color="ink")
    c.segment((x0, 0.75), (x0, 4.95), width=0.8)
