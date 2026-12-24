"""I2, Chapter 4, fig:cfs-nickel-flat. The flat tetracyanidonickelate ion from the record 1527717, from two sides."""

import math

from _i2_04 import _cut, centre, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
HALF = (("C", (0.659, 1.701, 0.357)), ("C", (1.594, -0.766, 0.579)), ("N", (1.015, 2.766, 0.585)), ("N", (2.592, -1.258, 0.921)))       # angstroms
HUES = {"C": "#334155", "N": "#2563EB"}


def frame():
    """Two directions in the plane of the ion and one upright to it, and all eight places in pm."""
    a, b = HALF[0][1], HALF[1][1]
    n = math.sqrt(sum(u * u for u in a))
    x = [u / n for u in a]
    z = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    n = math.sqrt(sum(u * u for u in z))
    z = [u / n for u in z]
    y = [z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0]]
    out = []
    for kind, p in HALF:
        q = [100 * sum(u * v for u, v in zip(p, e, strict=True)) for e in (x, y, z)]
        out += [(kind, q), (kind, [-u for u in q])]
    return out


@figure("i2-04-nickel-cyanide-flat", size=(FULL, 2.5), aspect="auto", kind="molecule-3d",
        alt="The same ion twice. From above: a nickel with four carbon atoms at right angles, at 186 pm, and a nitrogen behind each carbon. From the side all nine "
            "atoms lie in one line: the ion is flat.")
def nickel_cyanide_flat(c):
    page(c, FULL, 2.5)
    atoms = frame()
    assert max(abs(q[2]) for _, q in atoms) < 4                                          # no atom is 4 pm out of the plane
    a, b = atoms[0][1], atoms[2][1]
    angle = math.degrees(math.acos(sum(u * v for u, v in zip(a, b, strict=True)) / math.hypot(*a) / math.hypot(*b)))
    assert abs(angle - 90) < 1.0 and [round(math.hypot(*v)) for v in (a, b)] == [186, 186]
    k, t = 0.0072, math.radians(45)
    turned = [(kind, (q[0] * math.cos(t) - q[1] * math.sin(t), q[0] * math.sin(t) + q[1] * math.cos(t), q[2])) for kind, q in atoms]

    def put(o, side):
        p = [(kind, (o[0] + k * q[0], o[1] + k * (q[2] if side else q[1])), q[1]) for kind, q in turned]
        if not side:
            for i in range(4):
                for u, v, r in ((o, p[i][1], 0.33), (p[i][1], p[i + 4][1], 0.27)):
                    s, e, _ = _cut(u, v, r, 0.27)
                    c.segment(s, e, width=1.4)
            centre(c, o, "Ni", 0.33)
        for i, (kind, at, _) in enumerate(sorted(p, key=lambda w: -w[2])):
            c.circle(at, 0.27, fill=tint(HUES[kind], 0.72), color=HUES[kind], width=1.0)
            if not side or i > 3:
                c.label(at, rf"\mathrm{{{kind}}}", pos="center", size="footnotesize", tick=True, gap=0)
        if side:
            centre(c, o, "Ni", 0.33)
    put((3.4, 3.5), False)
    put((10.0, 3.5), True)
    c.text((3.4, 0.4), r"\strut from above, Ni to C 186 pm", gap=0)
    c.text((10.0, 0.4), r"\strut from the side: flat", gap=0)
