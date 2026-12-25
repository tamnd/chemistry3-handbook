"""P7, Chapter 11, fig:imp-what-a-fit-proves. From the points to a claim."""

import math

from _p7 import OXIDIZED, page
from _p7_11 import MARK, METAL, STRUT, WATER, circuit, tint

from chb.figlib import FULL, figure

HEADS = ("the points", "a circuit", "a good fit", "a claim")


@figure("p7-11-what-a-fit-proves", size=(FULL, 2.3), kind="map",
        alt="Four pictures in a row: points of an arc, a circuit, the points with a curve through them, and a cut through a cell with a question mark. The first two arrows between them are solid, with the words we choose and we compute. "
            "The third arrow is broken, and from below an arrow comes in from a box: a change, a known number, a third contact.")
def fit(c):
    page(c, FULL, 2.3)
    w, y0, y1 = 2.5, 2.35, 4.35
    xs = [0.15 + 3.55 * k for k in range(4)]
    for x, head in zip(xs, HEADS, strict=True):
        c.rounded_rect(x, y0, x + w, y1, 0.12, width=0.8, color="ink")
        c.text((x + w / 2, 4.75), STRUT + r"\textbf{" + head + "}")
    arc = [(1.0 * math.cos(math.radians(a)), 0.72 * math.sin(math.radians(a))) for a in range(5, 180, 17)]
    for k in (0, 2):
        o = (xs[k] + w / 2, 3.0)
        if k == 2:
            c.curve([(o[0] + 1.0 * math.cos(math.radians(a)), o[1] + 0.72 * math.sin(math.radians(a))) for a in range(0, 181, 6)], width=1.3)
        for x, y in arc:
            c.circle((o[0] + x, o[1] + y), 0.055, fill="ink", width=0.3, layer=MARK)
    x = xs[1]
    circuit(c, x + 0.12, x + w - 0.12, 3.35, rise=0.5, size=0.46)
    x = xs[3]
    for k, ink in enumerate((METAL, WATER, METAL)):
        a = x + 0.35 + 0.6 * k
        c.path([(a, 2.6), (a + 0.6, 2.6), (a + 0.6, 4.1), (a, 4.1)], closed=True, width=0.6, fill=tint(ink, 0.5 if ink is METAL else 0.8))
    c.text((x + w / 2, 3.35), STRUT + r"\textbf{?}")
    for k, words in enumerate(("choose", "compute", "")):
        a, b = xs[k] + w + 0.08, xs[k + 1] - 0.08
        c.arrow((a, 3.35), (b, 3.35), width=1.4, color=OXIDIZED if k == 2 else "ink", dash="dashed" if k == 2 else "solid")
        if words:
            c.text(((a + b) / 2, 2.0), STRUT + words)
    m = (xs[2] + w + xs[3]) / 2
    c.arrow((m, 1.25), (m, 3.2), width=1.4, color=OXIDIZED)
    c.rounded_rect(5.2, 0.45, 13.3, 1.25, 0.12, width=0.8, color=OXIDIZED, fill=tint(OXIDIZED, 0.92))
    c.text((9.25, 0.85), STRUT + "from outside: a change, a known number, a third contact")
