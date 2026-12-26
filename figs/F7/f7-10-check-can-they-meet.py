"""F7, Chapter 10, fig:cmb-check-twelve. Twelve pairs of clouds on two equal atoms of the z axis."""

from _f7_10 import MIRROR, atom, bond, clover, d_zz, p_cloud, page, paint, s_cloud, spot3
from chb.figlib import FULL, figure

PAIRS = [("s", "s"), ("s", "z"), ("s", "x"), ("z", "z"), ("x", "x"), ("x", "y"), ("z", "x"), ("s", "z^2"), ("s", "xz"), ("x", "xz"), ("xy", "xy"), ("s", "x^2 - y^2")]
WAY = {"x": (0, 0, 1), "y": (1, 0, 0), "z": (0, 1, 0)}                           # x up, y to the reader, z to the right


def add(a, b, s=1):
    return tuple(p + s * q for p, q in zip(WAY[a], WAY[b], strict=True))


def cloud(c, v, at, name, inward):
    """The cloud of one atom. inward = 1 for the left atom and -1 for the right one: a cloud along z has its plus half between the atoms."""
    if name == "s":
        return s_cloud(c, v, at, 0.4, 1, size="tiny")
    if name in WAY:
        return p_cloud(c, v, at, WAY[name], 0.68, inward if name == "z" else 1, size="tiny")
    if name == "z^2":
        return d_zz(c, v, at, 0.72, 1, WAY["z"], size="tiny")
    if name == "x^2 - y^2":
        return clover(c, v, at, WAY["x"], WAY["y"], 0.68, size="tiny")
    a, b = name
    return clover(c, v, at, add(a, b), add(a, b, -1), 0.68, size="tiny")


def words(name):
    if name == "s":
        return r"\mathrm{s}"
    return (r"\mathrm{p}" if len(name) == 1 else r"\mathrm{d}") + "_{" + name + "}"


@figure("f7-10-check-can-they-meet", size=(FULL, 3.55), kind="orbital",
        alt="Twelve numbered pairs of clouds. The two atoms of each pair stand on the z axis, which goes to the right. 1: s and s. 2: s and p z. 3: s and p x. 4: p z and p z. 5: p x and p x. 6: p x and p y. 7: p z and p x. 8: s and d z squared. 9: s and d xz. 10: p x and d xz. 11: d xy and d xy. 12: s and d x squared minus y squared.")
def twelve(c):
    page(c, FULL, 3.55)
    for k, (a, b) in enumerate(PAIRS):
        x, y = 1.85 + 3.38 * (k % 4), 7.55 - 2.5 * (k // 4)
        v = (26, 16, 1.14, (x, y))
        p, q = (0, -0.68, 0), (0, 0.68, 0)
        paint([*bond(c, v, (0, -1.35, 0), p, color="light", width=1.0), *bond(c, v, q, (0, 1.35, 0), color="light", width=1.0), *cloud(c, v, p, a, 1),
               *cloud(c, v, q, b, -1), *atom(c, v, p, r=0.045, lift=5), *atom(c, v, q, r=0.045, lift=5)])
        c.text((x - 1.45, y + 0.85), str(k + 1), color="mutedtext")
        c.label((x, y - 1.12), words(a) + r"\ \text{and}\ " + words(b), pos="center", size="small")
    v = (26, 16, 0.55, (6.3, 0.3))
    for name, way in WAY.items():
        tip = spot3(way, v)[0]
        c.arrow(v[3], tip, color=MIRROR if name == "z" else "muted", width=1.0)
        c.label(tuple(t + 0.28 * (t - o) for t, o in zip(tip, v[3], strict=True)), name, pos="center", size="small")
    c.text((6.0, 0.35), "the axes of all pairs:", pos="left", gap=0, size="small", color="mutedtext")
