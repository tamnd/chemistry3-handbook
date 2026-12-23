"""P3, Chapter 9, fig:ice-summary. From two sheets to a border, from the border to a map, from the map to a count."""

import math

from _p3_09 import ICE, LINES, STEAM, WATER, WORK, dot, ice_vapour, page, physics, tint, words

from chb.figlib import FULL, figure


@figure("p3-09-summary-ice-water-steam", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Four small pictures in a row, joined by arrows: two sheets that cross in a line; the line alone with its slope, the heat over T times the change of volume; the map of water with three lines; and the rule that counts freedoms.")
def summary(c):
    page(c, FULL, 3.0)
    w, gap = 2.8, 0.65
    for k, t in enumerate(("lowest potential", "a border", "a map", "a count")):
        x = 0.05 + k * (w + gap)
        c.rounded_rect(x, 1.7, x + w, 5.7, 0.15, color="muted", width=0.9, fill="white")
        words(c, x + w / 2, 6.15, t)
        if k < 3:
            c.arrow((x + w + 0.08, 3.7), (x + w + gap - 0.08, 3.7), color="ink", width=1.6)
    # two sheets
    P = lambda u, v, z: (0.35 + 1.45 * u + 0.75 * v, 2.3 + 0.95 * v + z)
    A = [P(0, 0, 0.35), P(1, 0, 1.15), P(1, 1, 1.15), P(0, 1, 0.35)]
    B = [P(0, 0, 1.15), P(1, 0, 0.25), P(1, 1, 0.25), P(0, 1, 1.15)]
    c.path(A, closed=True, fill=tint(ICE, 0.7), color=ICE, width=1.0, opacity=0.8)
    c.path(B, closed=True, fill=tint(WATER, 0.7), color=WATER, width=1.0, opacity=0.8)
    u = 0.8 / 1.7
    z = 0.35 + 0.8 * u
    c.segment(P(u, 0, z), P(u, 1, z), color="ink", width=2.4)
    words(c, 1.48, 1.2, "equal potentials", "mutedtext", size="small")
    # border
    x = 0.05 + w + gap
    c.path([(x + 0.45, 2.1), (x + 0.45, 5.3)], color="ink", width=1.0)
    c.path([(x + 0.45, 2.1), (x + 2.55, 2.1)], color="ink", width=1.0)
    c.segment((x + 0.8, 2.3), (x + 1.75, 5.2), color="ink", width=2.4)
    c.path([(x + 1.1, 3.22), (x + 1.7, 3.22), (x + 1.7, 5.05)], color=WORK, width=1.2, dash="dashed")
    words(c, x + 1.42, 2.88, r"$\mathrm{d}T$", WORK, size="small")
    words(c, x + 2.08, 4.1, r"$\mathrm{d}p$", WORK, size="small")
    words(c, x + w / 2, 1.2, r"$\dfrac{\mathrm{d}p}{\mathrm{d}T}=\dfrac{\Delta H}{T\,\Delta V}$", size="small")
    # map
    x += w + gap
    f = physics.Frame(c, (200, 700), (-5, 3), box=(x + 0.55, 2.0, x + 2.65, 5.4))
    sub = [(T, math.log10(ice_vapour(T) / 1e5)) for T in range(212, 274, 3)]
    sub = [q for q in sub if q[1] > -5] + [(273.16, math.log10(6.11657e-3))]
    vap = [(r[0], math.log10(r[1])) for r in LINES["water"]]
    for q in (sub, vap, [sub[-1], (264, 3)]):
        c.path([tuple(f(*p)) for p in q], color="ink", width=2.0)
    dot(c, f(*sub[-1]), "ink", 0.09)
    for n, T, y, col in (("ice", 206, 0.6, ICE), ("water", 390, 2.1, WATER), ("steam", 540, -2.2, STEAM)):
        words(c, *f(T, y), n, col, size="footnotesize")
    words(c, x + w / 2, 1.2, "three borders, one corner", "mutedtext", size="footnotesize")
    # count
    x += w + gap
    words(c, x + w / 2, 5.1, r"$\mathcal{F}=C-P+2$", WORK, size="small")
    for j, (t, n) in enumerate((("field", 2), ("line", 1), ("corner", 0))):
        y = 4.2 - 0.85 * j
        words(c, x + 0.25, y, t, pos="right", size="small")
        for i in range(2):
            c.circle((x + 1.75 + 0.62 * i, y), 0.22, n=36, fill=tint(WORK, 0.6) if i < n else "white", color=WORK if i < n else "muted", width=1.2)
    words(c, x + w / 2, 1.2, "what you may choose", "mutedtext", size="footnotesize")
