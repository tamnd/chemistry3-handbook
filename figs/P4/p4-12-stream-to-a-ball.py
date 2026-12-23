"""P4, Chapter 12, fig:cro-stream. The stream of B to a ball round A: the same number passes each ring."""

from _p4_12 import A_COL, B_COL, UNDER, WIDE, ball, lines, math, page, partner, tint, way

from chb.figlib import figure

N = 12
RINGS = (0.75, 1.55, 2.6)


@figure("p4-12-stream-to-a-ball", size=(WIDE, 2.5), kind="drawing",
        alt="A blue ball A in the middle of three rings. Twelve arrows come from all sides and pass through all rings to the inner one, where they end. "
            "Far out the arrows stand wide apart, and near the ball they stand close together.")
def stream(c):
    page(c, WIDE, 2.5)
    x, y = 3.9, 3.17
    for r, k in zip(RINGS[::-1], (0.95, 0.9, 0.82), strict=True):
        c.circle((x, y), r, color=A_COL if r == RINGS[0] else "muted", width=1.2 if r == RINGS[0] else 0.8, fill=tint(A_COL, k), layer=UNDER)
    for k in range(N):
        a = 2 * math.pi * (k + 0.5) / N
        u = (math.cos(a), math.sin(a))
        way(c, (x + 3.0 * u[0], y + 3.0 * u[1]), (x + RINGS[0] * u[0], y + RINGS[0] * u[1]), color=B_COL, width=1.2)
        if abs(u[1]) < 0.99:
            ball(c, x + 3.05 * u[0], y + 3.05 * u[1], "", B_COL, 0.13, k=0.4)
    partner(c, x, y, "A", 0.36)
    c.path([(x, y), (x + RINGS[0] * 0.62, y - RINGS[0] * 0.78)], color="ink", width=0.9)
    c.label((x + 0.42, y - 0.36), "d", pos="right", gap=1)
    lines(c, 7.6, 5.1, "far away:", "large ring,", "thin stream", pos="right")
    way(c, (7.5, 4.8), (x + 2.35, y + 1.15))
    lines(c, 7.6, 2.0, "at the ball:", "small ring,", "dense stream", pos="right")
    way(c, (7.5, 1.7), (x + 0.75, y - 0.35))
