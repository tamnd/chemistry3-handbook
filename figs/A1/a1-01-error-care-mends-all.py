"""A1, Chapter 1, fig:qst-care. A careful weighing of a spoon that came from the foot of a sorted heap."""

import math

from _a1 import ANALYTE, STRUT, cross, hook, page
from _a1_01 import EDGE, pack

from chb.figlib import FULL, figure

BIG, SMALL = 0.12, 0.06


def like(x, y, r):
    far = min(1.0, max(0.0, (abs(x) / 2.2 - 0.3) / 0.4))
    return max(far, 0.004) if r == BIG else max(0, 1 - 1.15 * far)


HEAP = pack([BIG] * 52 + [SMALL] * 420, lambda x, y, r: y >= r and (y + 1.25 * r) / 1.9 + abs(x) / 2.2 <= 1, (-2.2, 0, 2.2, 1.9), 3, tries=300000, like=like)


def grains(c, spots, x0, y0):
    for x, y, r in spots:
        c.circle((x0 + x, y0 + y), r, n=12 if r == BIG else 8, fill="#EBD48E" if r == BIG else "#8A6A3A", color=EDGE if r == BIG else None, width=0.4)


@figure("a1-01-error-care-mends-all", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Left: a heap with small dark grains in the middle and large yellow ones at the foot, and a scoop that takes only large ones at the foot, with a red cross. "
            "An arrow leads to a balance in a glass case. It shows 50.0000 grams, with a green hook.")
def care(c):
    page(c, FULL, 1.75)
    c.segment((0.15, 1.1), (5.2, 1.1), color="ink", width=1.2)
    grains(c, HEAP, 2.4, 1.1)
    c.path([(3.55, 1.72), (3.55, 1.0), (4.65, 1.0), (4.65, 1.72)], color=ANALYTE, width=2.0)
    c.segment((4.65, 1.5), (5.45, 2.0), color=ANALYTE, width=2.6)
    cross(c, 4.1, 2.35, 0.2)
    c.arrow((5.9, 2.0), (7.3, 2.0), color="muted", width=1.4)
    x0 = 9.6
    c.polygon([(x0 - 1.5, 1.75), (x0 + 1.5, 1.75), (x0 + 1.5, 4.2), (x0 - 1.5, 4.2)], fill="#F2F8FB", color="#5B8DB0", width=1.1)
    c.polygon([(x0 - 1.7, 0.95), (x0 + 1.7, 0.95), (x0 + 1.55, 1.75), (x0 - 1.55, 1.75)], fill="#E5E7EB", color="#374151", width=1.1)
    c.segment((x0, 1.75), (x0, 2.05), color="#374151", width=2.0)
    c.segment((x0 - 0.85, 2.05), (x0 + 0.85, 2.05), color="#374151", width=2.0)
    grains(c, pack([BIG] * 17, lambda x, y, r: y >= r and (y + r) / 0.75 + abs(x) / 1.0 <= 1.05, (-0.9, 0, 0.9, 0.8), 2, tries=60000), x0, 2.07)
    c.rounded_rect(x0 - 0.95, 1.1, x0 + 0.95, 1.62, 0.06, fill="#1F2937", color=None)
    c.text((x0, 1.36), STRUT + "50.0000 g", color="white")
    hook(c, 11.9, 1.4, 0.3)
    c.text((2.6, 0.4), STRUT + "from the foot of the heap")
    c.text((x0, 0.4), STRUT + "right in every digit")
    assert math.isclose(BIG, 2 * SMALL)
