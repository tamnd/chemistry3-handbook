"""F6, Chapter 8, fig:smo-lab-net. The net of a tetrahedron, the fold and the finished body, with the colours of the corners."""

from _f6_08 import ALL, FULL, GREY, INK, SOURCE, TETRA, arrow, canvas, figure, look, mark, math, say, solid, tint

S3 = math.sqrt(3) / 2


@figure("f6-08-lab-paper-tetrahedra", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left: a large triangle with sides of 12 cm. The middles of the three sides are joined with dashed lines. The three tips carry R, and the three middles carry B, Y and G. Middle: the three outer triangles are folded up. Right: the finished tetrahedron with R at the top.")
def net(c):
    canvas(c, FULL, 2.3)
    a, x, y = 4.4, 0.35, 0.95
    tips = [(x, y), (x + a, y), (x + a / 2, y + a * S3)]
    mids = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in ((tips[0], tips[1]), (tips[1], tips[2]), (tips[2], tips[0]))]
    c.polygon(tips, color=INK, fill=tint(GREY, 0.93), width=1.4)
    c.path(mids, closed=True, color=SOURCE, width=1.1, dash="dashed")
    for p in tips:
        mark(c, *p, "R", 0.22)
    for p, k in zip(mids, "BYG", strict=True):
        mark(c, *p, k, 0.22)
    say(c, x + a / 2, 0.3, "one side: 12 cm")
    # half folded: the three outer triangles stand up from the floor
    e = 1.55
    floor = [(e * math.sin(t), -e * math.cos(t), 0.0) for t in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
    up = math.radians(48)
    seen, on = [], lambda q: (7.3 + 0.95 * q[0], 2.35 + 0.95 * q[1])
    view = lambda p: look(p, 0, 62)
    parts = [(-9, [view(p) for p in floor], None)]
    h = e * math.sqrt(3) * S3
    for i in range(3):
        p, q = floor[i], floor[(i + 1) % 3]
        m = [(p[k] + q[k]) / 2 for k in range(3)]
        n = math.hypot(m[0], m[1])
        tip = (m[0] + h * math.cos(up) * m[0] / n, m[1] + h * math.cos(up) * m[1] / n, h * math.sin(up))
        assert abs(math.dist(p, tip) - math.dist(p, q)) < 1e-9
        pts = [view(p), view(q), view(tip)]
        parts.append((sum(t[2] for t in pts) / 3, pts, pts[2]))
    for _, pts, tip in sorted(parts, key=lambda t: t[0]):
        c.polygon([on(p) for p in pts], color=INK, fill=tint(GREY, 0.9), width=1.1)
        if tip:
            seen.append(tip)
    for tip in seen:
        mark(c, *on(tip), "R", 0.2)
    for p, k in zip(floor, "BYG", strict=True):
        mark(c, *on(view(p)), k, 0.2)
    say(c, 7.3, 0.3, "fold: the tips meet")
    solid(c, 11.6, 1.95, 1.55, TETRA, "RBYG", turn=20, tilt=16, r=0.22, edges=ALL, core="", sticks=False)
    say(c, 11.6, 0.3, "one edge: 6 cm")
    arrow(c, (4.75, 2.9), (5.5, 2.9), GREY)
    arrow(c, (9.2, 2.9), (9.95, 2.9), GREY)
