"""S14, Chapter 12, fig:des-helmet-from-inside. A helmet cut open, and what stands behind its two layers."""

import math

from _s14_12 import FILL, MARK, page, tint

from chb.figlib import FULL, figure

SHELL, FOAM = "#1D4ED8", "#B45309"


def arc(x, y, r, a, b, n=60):
    return [(x + r * math.cos(math.radians(a + (b - a) * k / n)), y + r * math.sin(math.radians(a + (b - a) * k / n))) for k in range(n + 1)]


def ring(c, x, y, r0, r1, fill, colour):
    c.path(arc(x, y, r1, 0, 180) + arc(x, y, r0, 180, 0), closed=True, color=colour, width=0.9, fill=fill)


@figure("s14-12-helmet-from-inside", size=(FULL, 2.0), kind="drawing",
        alt="A helmet cut open over a head. Outside is a thin hard shell, under it a thick layer of foam, then soft pads. Two round windows enlarge the layers: in the shell long "
            "chains lie tangled, and in the foam thin walls of such chains stand around bubbles of gas.")
def helmet(c):
    page(c, FULL, 2.0)
    x, y = 3.35, 0.45
    c.path(arc(x, y, 2.15, 0, 180), closed=True, color="#9CA3AF", width=0.8, fill="#F3E3D3", layer=FILL)
    ring(c, x, y, 2.15, 2.35, "#E5E7EB", "#6B7280")
    ring(c, x, y, 2.35, 3.0, tint(FOAM, 0.82), FOAM)
    for k in range(34):
        a, r = math.radians(6 + 5.1 * k), 2.52 + 0.31 * (k % 2)
        c.circle((x + r * math.cos(a), y + r * math.sin(a)), 0.11, color=FOAM, fill="white", width=0.6)
    ring(c, x, y, 3.0, 3.2, tint(SHELL, 0.5), SHELL)
    c.text((x, 1.5), "head", pos="center", color="mutedtext")
    # the two windows
    for u, v, p, colour in ((8.0, 3.75, (x + 3.1 * math.cos(0.9), y + 3.1 * math.sin(0.9)), SHELL), (8.0, 1.3, (x + 2.68 * math.cos(0.32), y + 2.68 * math.sin(0.32)), FOAM)):
        c.segment(p, (u - 1.05, v), color=MARK, width=0.8)
        c.circle((u, v), 1.05, color=MARK, fill="white", width=1.0)
    for k in range(6):
        t = [i / 40 for i in range(41)]
        phase, tilt = 1.7 * k, 0.55 * (k - 2.5)
        pts = []
        for s in t:
            a = -0.92 + 1.84 * s
            b = 0.3 * math.sin(7 * s + phase) + 0.16 * math.sin(13 * s + 2 * phase) + 0.3 * tilt
            if a * a + b * b < 0.92:
                pts.append((8.0 + a * math.cos(k) - b * math.sin(k), 3.75 + a * math.sin(k) + b * math.cos(k)))
        c.path(pts, color=SHELL if k % 2 else "#0D9488", width=1.5)
    for i in range(-2, 3):
        for j in range(-2, 3):
            p = (8.0 + 0.5 * i + 0.25 * (j % 2), 1.3 + 0.44 * j)
            if math.dist(p, (8.0, 1.3)) < 0.86:
                c.path([(p[0] + 0.25 * math.cos(math.radians(30 + 60 * k)), p[1] + 0.25 * math.sin(math.radians(30 + 60 * k))) for k in range(6)], closed=True,
                       color=FOAM, width=1.6)
    for v, name, one, two in ((3.75, "hard shell", "long chains, tangled:", "tough, spreads the blow"), (1.3, "foam", "bubbles with thin walls:", "crushed once, slows the head")):
        c.text((9.3, v + 0.48), r"\strut \textbf{" + name + "}", pos="right", gap=0)
        c.text((9.3, v), r"\strut " + one, pos="right", gap=0, size="footnotesize")
        c.text((9.3, v - 0.42), r"\strut " + two, pos="right", gap=0, size="footnotesize")
