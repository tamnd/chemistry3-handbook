"""Q2, Chapter 5, fig:sad-ring-profile. The energy along the way down from the half-chair to both sides."""
from _q2_05 import FULL, HYBRID, RING, STRUT, computed, figure, frame, laid_on, math, num, page, ring_draw, ring_place, way_down


@figure("q2-05-ring-profile", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="A curve with one hill, made of open circles. It begins low on the left, climbs to the half-chair in the middle and goes down on the right to a higher place. Three small rings stand on the curve: chair, half-chair and twist.")
def chart(c):
    page(c, FULL, 3.0)
    way = way_down()
    e = [q[1] for q in way]
    k = max(range(len(way)), key=lambda i: e[i])
    assert 0 < k < len(way) - 1 and abs(way[k][0]) < 1e-9 and e[0] < 4 < e[-1]
    assert all(a < b for a, b in zip(e[:k], e[1:k + 1], strict=True)) and all(a > b for a, b in zip(e[k:-1], e[k + 1:], strict=True))
    x0, y0, x1, y1 = 1.1, 1.15, 13.0, 7.0
    lo, hi = math.floor(way[0][0]) - 0.3, math.ceil(way[-1][0]) + 0.3
    top = 10 * math.ceil(e[k] / 10 + 1.6)
    f = frame(c, (lo, hi), (-3, top), (x0, y0, x1, y1))
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for t in range(0, top + 1, 10):
        c.segment(f(lo, t), f(lo, t) + (0.1, 0), color="ink", width=0.8)
        c.text(f(lo, t) - (0.12, 0), str(t), pos="left", gap=0, size="footnotesize")
    piece = 1 if hi - lo < 10 else 2
    for t in range(-20, 21, piece):
        if lo < t < hi:
            c.segment(f(t, -3), f(t, -3) + (0, 0.1), color="ink", width=0.8)
            c.text(f(t, -3) - (0, 0.28), num(t, 0), size="footnotesize")
    c.text(((x0 + x1) / 2, 0.35), STRUT + "length of the way, counted from the pass, Å·u$^{1/2}$")
    c.text((x0 - 0.15, y1 + 0.35), STRUT + "energy, kJ/mol", pos="right", gap=0)
    c.path([f(a, b) for a, b, _ in way], color=HYBRID, width=1.6)
    for a, b, _ in way:
        computed(c, f(a, b), HYBRID, r=2.2)
    axes = ring_place(way[k][2])[1]
    for i, name, dx in ((0, "chair", 0.95), (k, "half-chair", 0), (len(way) - 1, "twist", -0.95)):
        p = f(way[i][0], e[i]) + (dx, 1.25 if i != k else 0.95)
        ring_draw(c, p, laid_on(way[i][2], way[k][2])[0], scale=0.0066, turn=20, tilt=20, axes=axes, color=RING[name], h=False)
        c.text(p + (0, 0.72), STRUT + name, color=RING[name], gap=0)
