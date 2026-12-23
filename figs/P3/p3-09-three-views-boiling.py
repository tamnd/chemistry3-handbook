"""P3, Chapter 9, fig:ice-three-views. Water that boils at 50 degrees in a syringe: seen, as molecules, and in symbols."""

import math
import random

from _p3_09 import ICE, POOL, STEAM, STRUT, WATER, syringe, tint, vapour, water

from chb.figlib import FULL, figure, particles


@figure("p3-09-three-views-boiling", size=(FULL, 2.7), kind="three-views", panels=3,
        alt="Three views. What you see: a closed syringe with its tip up, water with bubbles in it, and an empty looking space above. What the particles do: crowded water molecules, and in the middle a round "
            "space with a few water molecules that fly about. What the symbols say: the vapour pressure at 50 degrees is 0.124 bar, and the pressure outside is 0.124 bar.")
def views(a, b, s):
    particles.three_views(a, b, s, height=11.5)
    p = syringe(a, 5.0, 9.3, 2.0, 9, 5, ((-0.6, 0.2, 0.07), (0.1, 0.45, 0.1), (0.6, 0.25, 0.06), (-0.3, 0.8, 0.11), (0.5, 0.85, 0.09), (0.0, 0.12, 0.05)))
    a.text((6.3, 6.6), STRUT + "50 °C", color="mutedtext", pos="right", size="footnotesize")
    assert p["surface"] < 9.3
    b.path([(0.15, 1.4), (9.85, 1.4), (9.85, 11.35), (0.15, 11.35)], closed=True, fill=POOL, color=None)
    x0, y0, r0 = 5.0, 6.4, 3.0
    b.circle((x0, y0), r0, fill="white", color=WATER, width=1.0)
    rng = random.Random(4)
    done = []
    for _ in range(9000):
        x, y = rng.uniform(0.65, 9.35), rng.uniform(1.85, 10.9)
        if (x - x0) ** 2 + (y - y0) ** 2 < (r0 + 0.5) ** 2 or any((x - u) ** 2 + (y - v) ** 2 < 0.86 ** 2 for u, v in done):
            continue
        done.append((x, y))
        water(b, x, y, 0.3, rng.uniform(0, 360))
    for x, y, t, to in ((3.6, 7.4, 30, 200), (5.4, 8.2, 200, 20), (6.6, 6.2, 120, 285), (4.3, 5.4, 280, 110), (5.6, 4.6, 10, 235)):
        water(b, x, y, 0.3, t)
        u, v = math.cos(math.radians(to)), math.sin(math.radians(to))
        b.arrow((x + 0.45 * u, y + 0.45 * v), (x + 1.1 * u, y + 1.1 * v), color=STEAM, width=0.9)
    b.text((5.0, 0.7), STRUT + "only water inside", color="mutedtext", size="footnotesize")
    assert round(vapour(323.15), 3) == 0.124
    s.text((5.0, 9.9), STRUT + "the vapour pushes", color=STEAM)
    s.text((5.0, 8.5), r"$p^*(50\,^\circ\mathrm{C}) = 0.124$ bar", color=STEAM)
    s.text((5.0, 6.9), STRUT + "the pressure outside", color=ICE)
    s.text((5.0, 5.5), r"$p = 0.124$ bar", color=ICE)
    s.rounded_rect(1.2, 1.9, 8.8, 4.2, 0.3, color=WATER, width=1.0, fill=tint(WATER, 0.9))
    s.text((5.0, 3.05), r"$p^* = p$: \strut it boils", color=WATER)
