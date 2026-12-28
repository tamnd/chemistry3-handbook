"""Q2, Chapter 4, fig:min-forces-sum. The three forces of water, on the atoms and put one behind the other."""
from _q2_04 import BAD, FULL, HYBRID, SLOPE, STRUT, figure, lines, np, page, walk, water

COLORS = (BAD, HYBRID, SLOPE)


@figure("q2-04-forces-sum-to-zero", size=(FULL, 2.4), kind="drawing",
        alt="Left, the water molecule with three arrows, red at the oxygen atom, blue at the first hydrogen atom and green at the second one. Right, the same three arrows, each beginning where the one before it ends. They form a closed, thin triangle.")
def drawing(c):
    page(c, FULL, 2.4)
    w = walk("water-bent")[0]
    f, k = -w["g"][:, :2], 8.0
    assert np.abs(f.sum(axis=0)).max() < 1e-6
    q = water(c, (3.0, 3.3), w["xyz"], scale=0.0235)
    for p, v, r, color in zip(q, f, (0.36, 0.27, 0.27), COLORS, strict=True):
        u = v / np.linalg.norm(v)
        c.arrow(p + r * u, p + r * u + k * v, color=color, width=2.2)
    lines(c, 3.0, 0.5, "each force at its own atom", color="muted")
    c.segment((6.6, 0.4), (6.6, 5.7), color="light", width=0.6)
    k, at = 22.0, np.array([8.35, 1.6])
    first = at
    for v, name, side, color in zip(f, ("O", "H1", "H2"), ((-0.25, 0.3), (0.1, 0.3), (0.55, -0.1)), COLORS, strict=True):
        c.arrow(at, at + k * v, color=color, width=2.2)
        c.text(at + k * v / 2 + side, STRUT + name, color=color, gap=0)
        at = at + k * v
    assert np.abs(at - first).max() < 1e-3
    c.point(first, color="ink", r=2.4)
    c.text(first + (0.2, -0.1), STRUT + "start and end", pos="right", gap=0, color="muted", size="footnotesize")
    lines(c, 10.0, 0.5, "one behind the other: sum zero", color="muted")
