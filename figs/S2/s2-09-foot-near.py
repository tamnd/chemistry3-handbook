"""S2, Chapter 9, fig:drp-foot-near. The water strider, and one foot in a lens: fine hairs, dry leg, water that bends."""

import math

import numpy as np
from _s2 import CM, INK, WATER, Art, box, inside, lens, page
from _s2_09 import FLAT, POND, POND_LINE, strider, surface

from chb.figlib import FULL, figure

COLOURS = "real"
AT, R = (8.35, 3.45), 2.5


@figure("s2-09-foot-near", size=(FULL, 2.6), kind="drawing",
        alt="On the left a water strider stands on the water. On the right a lens shows one foot of it. The end of the leg lies on the water and has many fine hairs. "
            "Under it the water bends down like a shallow bowl, and it has no hole.")
def foot_near(c):
    page(c, FULL, 2.6)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, CM * 2.6 - 0.05, 0.3), "#E4F3FA", "#C9B99C", 1.0)
    b = Art(c, (2.75, 2.9), 0.98)
    line = surface(-2.72, 10.84, [f[2][0] for f in FLAT], 0.12, 0.2)
    b.shape([*line, (10.84, -2.6), (10.78, -2.76), (10.68, -2.85), (10.55, -2.88), (-2.45, -2.88), (-2.58, -2.85), (-2.67, -2.76), (-2.72, -2.6)], POND, None)
    b.stroke(line, POND_LINE, 2.0, soft=False)
    m = b.sub((0, -0.1))
    strider(m, FLAT, dents=False)
    foot = m.T([(2.3, 0.0)])[0]
    a.c.path(a.T([(foot[0] + 0.38 * math.cos(t), foot[1] + 0.38 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)]), color=INK, width=1.4, closed=True)
    a.stroke([(foot[0] + 0.36, foot[1] + 0.12), (AT[0] - R, AT[1])], INK, 1.2, soft=False)
    # what the lens shows
    d = Art(c, AT)
    t = np.linspace(0, 2 * math.pi, 200)
    rim = np.stack([R * np.cos(t), R * np.sin(t)], axis=1)
    d.shape(rim, "#F3FAFD", None)
    x = np.linspace(-R, R, 240)
    y = -0.25 - 0.95 * np.exp(-((x - 0.05) / 1.6) ** 4)
    keep = np.hypot(x, y) < R
    top = np.stack([x[keep], y[keep]], axis=1)
    a0, a1 = math.atan2(top[-1][1], top[-1][0]), math.atan2(top[0][1], top[0][0]) + (0 if top[0][1] > 0 else 2 * math.pi)
    low = [(R * math.cos(u), R * math.sin(u)) for u in np.linspace(a0, a1 - 2 * math.pi, 60)]
    d.shape([*top, *low], WATER, None)
    d.stroke(top, POND_LINE, 3.0, soft=False)
    leg = np.array([(-1.72, 1.55), (-1.35, 0.35), (-1.0, -0.42), (-0.55, -0.72), (0.95, -0.72)])
    rng = np.random.default_rng(9)
    for p, q in zip(leg, leg[1:], strict=False):
        n = max(3, int(np.hypot(*(q - p)) / 0.085))
        u = (q - p) / np.hypot(*(q - p))
        for s in np.linspace(0, 1, n):
            o = p + s * (q - p)
            for side in (1, -1):
                e = o + 0.42 * (np.array([-u[1], u[0]]) * side * 0.85 + u * 0.55) * rng.uniform(0.85, 1.05)
                if inside(rim * 0.98, [e])[0]:
                    d.stroke([o, e], "#4B3A2A", 0.9, soft=False)
    d.stroke(leg, INK, 9.0, soft=False)
    d.stroke(leg, "#5B4632", 6.0, soft=False)
    lens(c, AT, R, handle=-26.0)
