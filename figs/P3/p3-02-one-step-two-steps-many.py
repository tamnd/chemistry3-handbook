"""P3, Chapter 2, fig:acc-steps. One mole from 3 bar to 1 bar at 300 K in one step, in two steps and in many (ex. of the text)."""

import numpy as np
from _p3 import STRUT, WORK, page, tint
from _p3_02 import COOL, litres, slow_work, stairs

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 2.4
WAYS = (("one step", [3, 1]), ("two steps", [3, 2, 1]), ("many steps", None))
KJ = [stairs(300, w) / 1000 if w else slow_work(300, 3, 1) / 1000 for _, w in WAYS]
assert [round(v, 2) for v in KJ] == [1.66, 2.08, 2.74]


@figure("p3-02-one-step-two-steps-many", size=(W, H), kind="graph",
        alt="Three graphs of pressure against volume for one mole that grows from 8.3 to 24.9 litres at 300 kelvin. One step against 1 bar: a flat area of 1.66 kilojoules. Two steps, at 2 bar and at 1 bar: 2.08 kilojoules. Many "
            "steps: the whole area below the curve, 2.74 kilojoules.")
def steps(c):
    page(c, W, H)
    for k, ((name, way), kj) in enumerate(zip(WAYS, KJ, strict=True)):
        x = 0.75 + 4.45 * k
        f = ph.Frame(c, (4, 28), (0, 3.4), box=(x, 0.95, x + 3.5, 4.9))
        v = np.linspace(litres(300, 3), litres(300, 1), 60)
        curve = [tuple(f(a, 3 * litres(300, 3) / a)) for a in v]
        if way:
            pts, now = [], litres(300, way[0])
            for p in way[1:]:
                pts += [tuple(f(now, p)), tuple(f(litres(300, p), p))]
                now = litres(300, p)
        else:
            pts = curve
        c.polygon([tuple(f(v[0], 0)), *pts, tuple(f(v[-1], 0))], fill=tint(WORK, 0.7), color=None)
        c.path(curve, color=COOL, width=1.0, dash="solid" if way is None else "dashed")
        c.path(pts, color=WORK, width=2.0)
        if way:
            c.segment(f(v[0], 3), f(v[0], way[1]), color=WORK, width=1.2, dash="dashed")
        c.segment(f(4, 0), f(28, 0), color="ink", width=1.0)
        c.segment(f(4, 0), f(4, 3.4), color="ink", width=1.0)
        for p in (1, 2, 3):
            c.text((x - 0.08, f(4, p)[1]), STRUT + str(p), pos="left", gap=0)
            c.segment(f(4, p), f(4.6, p), color="ink", width=0.7)
        for a, t in ((v[0], "8.3 L"), (v[-1], "24.9 L")):
            c.text((f(a, 0)[0], 0.65), STRUT + t)
        for q in ((v[0], 3), (v[-1], 1)):
            c.point(f(*q), color="ink", r=2.8)
        c.text((x + 1.75, 0.2), STRUT + name)
        c.text(f(15.4, 0.5), STRUT + f"{kj:.2f} kJ", color=WORK)
    c.text((0.35, 5.4), "$p$ (bar)", pos="right", gap=0)
    c.text((12.2, 3.9), STRUT + "300 K", color=COOL)
