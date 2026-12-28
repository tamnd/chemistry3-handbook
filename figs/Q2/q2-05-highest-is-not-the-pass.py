"""Q2, Chapter 5, fig:sad-highest. The ground around the high pass: what is higher and what is lower."""
from _q2_05 import BACK, BAD, FULL, HIGH, HYBRID, LEFT, MIDDLE, STRUT, VALLEYS, down, figure, frame, height, lines, math, np, num, page, pl, tint

XR, YR = (-1.35, 0.35), (0.3, 1.6)


@figure("q2-05-highest-is-not-the-pass", size=(FULL, 3.5), kind="graph",
        alt="A map of the ground around the high pass. Places higher than the pass are red, lower ones blue. The blue parts form two bays, one with the left valley and one with the middle valley, and they touch only at the pass. A black line goes from valley to valley through the pass. A dashed straight line goes over red ground, and its highest point is marked +3.4.")
def chart(c):
    page(c, FULL, 3.5)
    f = frame(c, XR, YR, (1.3, 1.0, 10.72, 8.2))
    z0, n, m = height(*HIGH), 85, 65
    dx, dy = (XR[1] - XR[0]) / n, (YR[1] - YR[0]) / m
    for i in range(n):
        for j in range(m):
            x, y = XR[0] + (i + 0.5) * dx, YR[0] + (j + 0.5) * dy
            d = height(x, y) - z0
            k = min(1.0, abs(d) / 90)
            color = tint(BAD if d > 0 else HYBRID, 0.86 - 0.5 * k)
            a, b = f(x - dx / 2, y - dy / 2), f(x + dx / 2, y + dy / 2)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color=color, fill=color, width=0.3, layer=BACK)
    for p in pl.contour(height, (*XR, *YR), z0, n=150):
        c.path(f.pts(p[:, 0], p[:, 1]), color="#475569", width=0.9)
    way = down(HIGH, 1)[::-1] + down(HIGH, -1)
    c.path([f(*p) for p in way], color="ink", width=2.0)
    a, b = np.array(VALLEYS["left"]), np.array(VALLEYS["middle"])
    t = max(np.linspace(0, 1, 2001), key=lambda s: height(*(a + s * (b - a))))
    top = a + t * (b - a)
    assert num(height(*top), 1, sign=True) == "+3.4"
    c.path([f(*a), f(*b)], color="ink", width=1.6, dash="dashed")
    c.point(f(*top), color="ink", r=2.6)
    c.text(f(*top) + (0.15, 0.3), STRUT + "+3.4", pos="right", gap=0, halo=True)
    c.circle(f(*HIGH), abs(f(0.2, 0)[0] - f(0, 0)[0]), color="ink", width=0.9, dash="dotted")
    c.point(f(*HIGH), color="ink", r=3.0)
    c.text(f(*HIGH) + (-0.25, -0.35), STRUT + "pass, −40.7", pos="left", gap=0, halo=True)
    for name, color, d in (("left", LEFT, (0.35, 0.25)), ("middle", MIDDLE, (-0.1, -0.45))):
        q = f(*VALLEYS[name])
        c.point(q, color=color, r=3.0)
        c.text(q + d, STRUT + name + " valley", pos="right" if name == "left" else "center", gap=0, color=color, halo=True)
    x0, y0, x1, y1 = f(XR[0], YR[0])[0], f(XR[0], YR[0])[1], f(XR[1], YR[1])[0], f(XR[1], YR[1])[1]
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.8)
    for v in (-1.0, -0.5, 0.0):
        c.text(f(v, YR[0]) - (0, 0.28), num(v, 1), size="footnotesize")
    for v in (0.5, 1.0, 1.5):
        c.text(f(XR[0], v) - (0.12, 0), num(v, 1), pos="left", gap=0, size="footnotesize")
    c.text((x1 - 0.1, y0 - 0.32), "$x$", gap=0)
    c.text((x0 - 0.75, (y0 + y1) / 2), "$y$", gap=0)
    for y, color, words in ((6.6, BAD, ("higher than", "the pass")), (5.0, HYBRID, ("lower than", "the pass"))):
        c.polygon([(11.0, y - 0.05), (11.4, y - 0.05), (11.4, y + 0.35), (11.0, y + 0.35)], color=color, fill=tint(color, 0.5), width=0.8)
        lines(c, 11.55, y + 0.3, *words, pos="right")
    ring = [height(HIGH[0] + 0.2 * math.cos(u), HIGH[1] + 0.2 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 3600, endpoint=False)]
    assert round(100 * np.mean(np.array(ring) > z0)) == 46 and 10.5 < max(ring) - z0 < 11.2
    lines(c, 11.0, 3.4, "On the dotted", "circle 46\\% of", "the ground is", "higher.", pos="right")
