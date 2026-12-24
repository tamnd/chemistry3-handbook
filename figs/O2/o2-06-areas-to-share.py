"""O2, Chapter 6, fig:alp-areas. From the areas of two lines to the share of enol, for 85 % enol."""

import numpy as np
from _o2 import page, tint
from _o2_01 import say
from _o2_06 import ENOL_INK, KETO_INK

from chb.figlib import FULL, figure

H = 2.3
SHARE = 0.85
LINES = ((ENOL_INK, "CH of the enol", 1, SHARE), (KETO_INK, r"\(\mathrm{CH_2}\) of the keto form", 2, 1 - SHARE))


@figure("o2-06-areas-to-share", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Three steps from left to right. First two lines of a spectrum with filled areas: blue 0.85 from one H atom, brown 0.30 from two H atoms. Then each area is divided by its number of H atoms: 0.85 and 0.15. "
            "Then one bar with 85 parts blue and 15 parts brown.")
def areas(c):
    page(c, FULL, H)
    base = 1.35
    for x, (ink, words, n, s) in zip((1.4, 3.9), LINES, strict=True):
        w, area = 0.16, n * s
        t = np.linspace(-0.95, 0.95, 121)
        pts = [(x + v, base + 3.0 * area * w ** 2 / (v ** 2 + w ** 2)) for v in t]
        c.path([(x - 0.95, base), *pts, (x + 0.95, base)], color=None, closed=True, fill=tint(ink, 0.6))
        c.path(pts, color=ink, width=1.2)
        say(c, x, base + 3.0 * area + 0.35, f"{area:.2f}", ink)
        say(c, x, 0.85, words)
        say(c, x, 0.4, "1 H atom" if n == 1 else "2 H atoms", "mutedtext")
    c.segment((0.3, base), (5.0, base), color="ink", width=0.8)
    say(c, 2.65, 5.45, r"\textbf{areas}")
    c.arrow((5.2, 3.0), (6.0, 3.0), color="muted", width=1.0)
    for y, (ink, _, n, s) in zip((3.75, 2.25), LINES, strict=True):
        say(c, 6.3, y, f"{n * s:.2f} : {n} = \\textbf{{{s:.2f}}}", ink, "right")
    say(c, 7.55, 5.45, r"\textbf{molecules}")
    c.arrow((9.0, 3.0), (9.8, 3.0), color="muted", width=1.0)
    x0, w, low, high = 10.6, 1.0, 1.2, 4.7
    cut = low + (1 - SHARE) * (high - low)
    c.polygon([(x0, cut), (x0 + w, cut), (x0 + w, high), (x0, high)], color="white", width=1.0, fill=ENOL_INK)
    c.polygon([(x0, low), (x0 + w, low), (x0 + w, cut), (x0, cut)], color="white", width=1.0, fill=KETO_INK)
    say(c, x0 + w + 0.15, (cut + high) / 2, "85 \\% enol", ENOL_INK, "right")
    say(c, x0 + w + 0.15, (cut + low) / 2, "15 \\%", KETO_INK, "right")
    say(c, 11.4, 5.45, r"\textbf{share}")
