"""A1, Chapter 2, fig:sep-three-views. Wet sand as one sees it, as particles, and as a sum of volumes."""

import math

import numpy as np
from _a1_02 import ANALYTE, STRUT, TITRANT, W, brine, funnel, grain, ion, lines, page

from chb.figlib import FULL, figure

H = 2.45


@figure("a1-02-three-views-wet-sand", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three pictures. What you see: a filter with damp sand. What the particles do: two grains with a film of water between and around them, with plus and minus ions in the "
            "film. What you write: 6 mL of 60 mL stay, so the share that stays is one tenth.")
def views(c):
    page(c, FULL, H)
    s = W / 3
    for i, t in enumerate(("What you see", "What the particles do", "What you write")):
        c.text(((i + 0.5) * s, 5.8), STRUT + f"\\textbf{{{t}}}")
        if i:
            c.segment((i * s, 0.2), (i * s, 6.0), color="light", width=0.8)
    funnel(c, s / 2, 1.9, h=2.7, half=1.8, sand=0.72, film=0.75, seed=3, r=0.1)
    lines(c, s / 2, 0.6, ("dark, damp sand,", "no water in sight"), color="mutedtext")
    rng = np.random.default_rng(4)
    big = ((1.5 * s - 0.93, 3.6, 0.8), (1.5 * s + 0.93, 3.55, 0.82), (1.5 * s, 2.1, 0.78))
    for x, y, r in big:
        c.circle((x, y), r + 0.3, n=60, fill=brine(0.9), color=None)
    c.polygon([(x, y) for x, y, _ in big], fill=brine(0.9), color=None)
    for x, y, r in big:
        grain(c, x, y, r, rng, width=1.0)
    placed = []
    for _ in range(40000):
        x, y = rng.uniform(s + 0.1, 2 * s - 0.1), rng.uniform(0.7, 5.0)
        d = [math.hypot(x - a, y - b) - r for a, b, r in big]
        if min(d) > 0.13 and (min(d) < 0.17 or (abs(x - 1.5 * s) < 0.3 and 2.7 < y < 3.6)) and all(math.hypot(x - a, y - b) > 0.36 for a, b in placed):
            placed.append((x, y))
            ion(c, x, y, "+-"[len(placed) % 2], ANALYTE if len(placed) % 2 == 0 else TITRANT, r=0.11)
        if len(placed) == 24:
            break
    assert len(placed) >= 16, len(placed)
    lines(c, 1.5 * s, 0.35, ("a film that does not fall",), color="mutedtext")
    x = 2.5 * s
    lines(c, x, 4.6, ("60 mL went in", "54 mL ran out", "6 mL stay"), step=0.5)
    c.segment((x - 1.3, 3.75), (x + 1.3, 3.75), color="muted", width=0.8)
    c.text((x, 2.9), r"$\displaystyle \frac{6}{60} = 0.100$")
    lines(c, x, 1.6, ("a tenth of the water,", "and a tenth of the salt"), color=ANALYTE)
    assert 60 - 54 == 6
