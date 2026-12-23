"""I1, Chapter 12, the problems: a lamp without a label, a crystal of xenon difluoride, and the clock in a rock."""

import math

import numpy as np
from _i1_12 import GOLD, MARK, TONE, ball, page

from chb.figlib import FULL, figure, models

LINES = {"He": (447.15, 471.31, 492.19, 501.57, 587.56, 667.82), "Ne": (540.06, 585.25, 638.30, 640.22, 650.65, 659.90, 692.95),
         "Kr": (427.40, 431.96, 446.37, 450.24, 556.22, 557.03, 587.09), "Xe": (473.42, 480.70, 482.97, 491.65, 492.32, 631.81)}
A, C, LONG = 431.5, 699.0, 197.7                        # pm, the cell of XeF2 and its bond
HALF, SHARE = 1.25, 0.107                               # 10^9 years, and the share of the decays that give argon


def hue(nm):
    """A colour for a wavelength in air, close to what an eye sees, as three numbers from 0 to 255."""
    stops = ((400, (106, 0, 168)), (440, (52, 52, 255)), (480, (0, 170, 235)), (500, (0, 190, 120)), (530, (60, 205, 0)), (570, (205, 225, 0)), (590, (255, 200, 0)),
             (610, (255, 125, 0)), (640, (245, 30, 20)), (700, (170, 0, 0)))
    for (a, p), (b, q) in zip(stops, stops[1:], strict=False):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(u + t * (v - u)):02X}" for u, v in zip(p, q, strict=True))
    raise ValueError(nm)


@figure("i1-12-problem-lamp-spectrum", size=(FULL, 3.0), kind="spectrum",
        alt="Five dark strips with bright lines from 420 to 700 nanometres. The lamp has lines at 427, 432, 446, 450, 557 and 587. "
            "Below are helium with 447, 471, 492, 502, 588 and 668; neon with 540, 585 and five red lines; krypton with 427, 432, 446, 450, "
            "556, 557 and 587; xenon with five blue lines and one at 632.")
def lamp(c):
    page(c, FULL, 3.0)
    X = lambda nm: 1.75 + (nm - 420) * 0.0395                                                       # noqa: E731
    rows = (("the lamp", LINES["Kr"], 6.55), ("helium", LINES["He"], 5.05), ("neon", LINES["Ne"], 4.0), ("krypton", LINES["Kr"], 2.95), ("xenon", LINES["Xe"], 1.9))
    for name, lines, y in rows:
        c.polygon([(X(420), y - 0.4), (X(700), y - 0.4), (X(700), y + 0.4), (X(420), y + 0.4)], fill="#111827", color="ink", width=1.8 if y > 6 else 0.8)
        for nm in lines:
            c.segment((X(nm), y - 0.4), (X(nm), y + 0.4), color=hue(nm), width=1.7)
        c.text((X(420) - 0.12, y), name, pos="left", gap=0, size="footnotesize")
    c.segment((X(587.3), 5.95), (X(587.3), 1.3), color="muted", dash="dotted", width=0.9)
    c.text((X(587.3), 5.8), "587", pos="right", gap=3, size="scriptsize", color="muted")
    c.segment((X(420), 1.2), (X(700), 1.2), width=1.0)
    for nm in range(420, 701, 20):
        c.segment((X(nm), 1.2), (X(nm), 1.1 if nm % 40 else 1.05), width=0.9)
        if nm % 40 == 20:
            c.text((X(nm), 1.05), str(nm), pos="below", gap=1, size="footnotesize")
    c.text((X(560), 0.3), "wavelength in air (nm)", size="footnotesize")


@figure("i1-12-problem-crystal-of-xef2", size=(0.8 * FULL, 2.9), panels=2, kind="crystal",
        alt="Left, an upright box with a square base, 431.5 by 431.5 by 699 picometres. A straight molecule F Xe F stands along the "
            "height at each of the eight corners, and one stands in the middle. Right, the base from above: xenon at the four "
            "corners, and the middle molecule in grey, half a cell higher.")
def crystal(a, b):
    k = 1 / 200
    turn, tilt = 24, 14
    flat = lambda p: tuple(models.view(k * np.asarray(p, float), turn, tilt)[:2])                   # noqa: E731
    deep = lambda p: float(models.view(k * np.asarray(p, float), turn, tilt)[2])                    # noqa: E731
    corners = [(x, z, y) for x in (0, A) for z in (0, C) for y in (0, A)]
    for i, p in enumerate(corners):
        for q in corners[i + 1:]:
            if sum(u != v for u, v in zip(p, q, strict=True)) == 1:
                back = (0 in (p[2], q[2]) and p[2] == q[2] == 0) or min(deep(p), deep(q)) == min(map(deep, corners))
                a.segment(flat(p), flat(q), color="muted", width=0.8, dash="dashed" if back else "solid")
    atoms = [((x, z, y), "Xe") for x, z, y in [*corners, (A / 2, C / 2, A / 2)]]
    parts = []
    for p, _ in atoms:
        for s in (-1, 1):
            q = (p[0], p[1] + s * LONG, p[2])
            parts.append((deep(p) - 0.001, lambda p=p, s=s: a.segment(flat(p), flat((p[0], p[1] + 0.85 * s * LONG, p[2])), color="muted", width=1.8)))
            parts.append((deep(q), lambda q=q: ball(a, *flat(q), "F", 0.19, show="none")))
        parts.append((deep(p), lambda p=p: ball(a, *flat(p), "Xe", 0.29, show="none")))
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()
    u, v = flat((A, 0, A)), flat((A, C, A))
    a.text((max(u[0], v[0]) + 0.35, (u[1] + v[1]) / 2 + 0.65), "699", pos="right", gap=0, size="footnotesize")
    u, v = flat((0, 0, A)), flat((A, 0, A))
    a.text(((u[0] + v[0]) / 2, min(u[1], v[1]) - 1.3), "431.5", pos="center", gap=0, size="footnotesize")
    a.caption = "the cell (lengths in pm)"
    w = k * A * 1.25
    b.polygon([(0, 0), (w, 0), (w, w), (0, w)], color="muted", width=1.0)
    for x, y in ((0, 0), (w, 0), (0, w), (w, w)):
        ball(b, x, y, "Xe", 0.36)
    b.circle((w / 2, w / 2), 0.36, fill="#E5E7EB", color="muted", width=1.0)
    b.text((w / 2, w / 2), "Xe", size="footnotesize", color="muted")
    b.text((w / 2, w / 2 - 0.42), "half a cell up", pos="below", gap=1, size="scriptsize", color="muted")
    b.text((w / 2, -0.55), "431.5", size="footnotesize")
    b.caption = "its base from above"


@figure("i1-12-problem-age-of-a-rock", size=(0.9 * FULL, 2.8), kind="graph",
        alt="A rising curve: the ratio of argon-40 to potassium-40 against the age in billions of years, from 0 at 0 over 0.08 at 1 "
            "and 0.107 at 1.25 to 0.216 at 2. Grid lines help to read an age from a ratio.")
def rock(c):
    w = 0.9 * FULL
    page(c, w, 2.8)
    ratio = lambda t: SHARE * (2 ** (t / HALF) - 1)                                                 # noqa: E731
    assert abs(ratio(HALF) - SHARE) < 1e-12 and abs(ratio(0.69) - 0.0500) < 6e-4 and abs(ratio(0.17) - 0.0107) < 7e-4
    X = lambda t: 1.6 + 4.75 * t                                                                    # noqa: E731
    Y = lambda r: 1.2 + 25.5 * r                                                                    # noqa: E731
    for t in np.arange(0, 2.01, 0.1):
        c.segment((X(t), Y(0)), (X(t), Y(0.2)), color="light", width=0.9 if round(10 * t) % 5 == 0 else 0.4)
    for r in np.arange(0, 0.2001, 0.01):
        c.segment((X(0), Y(r)), (X(2), Y(r)), color="light", width=0.9 if round(100 * r) % 5 == 0 else 0.4)
    c.arrow((X(0), Y(0)), (X(2.08), Y(0)), width=1.1)
    c.arrow((X(0), Y(0)), (X(0), Y(0.215)), width=1.1)
    for t in (0, 0.5, 1, 1.5, 2):
        c.text((X(t), Y(0)), f"{t:g}", pos="below", gap=4, size="footnotesize")
    for r in (0, 0.05, 0.1, 0.15, 0.2):
        c.text((X(0), Y(r)), f"{r:.2f}" if r else "0", pos="left", gap=4, size="footnotesize")
    c.curve([(X(t), Y(ratio(t))) for t in np.linspace(0, HALF * math.log2(1 + 0.2 / SHARE), 120)], color=TONE["Ar"], width=2.2)
    c.circle((X(HALF), Y(SHARE)), 0.11, fill=GOLD, color="ink", width=0.7)
    c.text((X(HALF), Y(SHARE)), "one half-life", pos="below right", gap=4, size="footnotesize", color=MARK)
    c.text((X(1), 0.3), "age (billions of years)", size="footnotesize")
    c.text((X(0) + 0.25, Y(0.212)), "atoms of argon-40 for each atom of potassium-40", pos="right", gap=0, size="footnotesize")
