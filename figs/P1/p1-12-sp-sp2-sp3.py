"""P1, Chapter 12, fig:mag-sp-sp2-sp3. The three sets of equal mixes: two, three and four of them."""

import math

from _p1_12 import CORNERS, body, mix_angle, turned

from chb.figlib import FULL, figure


@figure("p1-12-sp-sp2-sp3", size=(FULL, 2.45), kind="orbital",
        alt="Three sets of equal lobes on one atom. Two lobes point in opposite directions, 180 degrees. Three lobes lie in a "
            "plane, 120 degrees apart. Four lobes point to the corners of a tetrahedron, 109.5 degrees apart.")
def three_sets(c):
    c.fixed = 1.0
    k = 0.41
    sets = ((0, 1 / 2, [(1, 0, 0), (-1, 0, 0)], r"\mathrm{sp}", "½ s"),
            (4.6, 1 / 3, [(math.cos(math.radians(a)), math.sin(math.radians(a)), 0) for a in (90, 210, 330)],
             r"\mathrm{sp^2}", "⅓ s"),
            (9.2, 1 / 4, [turned(v, 20, 22) for v in CORNERS], r"\mathrm{sp^3}", "¼ s"))
    for x, w, axes, name, share in sets:
        for v in sorted(axes, key=lambda q: q[2]):
            body(c, (x, 0), w, v, k, back=False, light=0.35 if v[2] > 0.3 else 0.6, stick=0.25)
        c.label((x, 2.0), name, pos="above", gap=2)
        c.text((x, -1.75), f"{share}: {mix_angle(w):.1f}°".replace(".0°", "°"), pos="below", gap=2)
