"""P8, Chapter 9: the end view of MCM-41 to scale, with one molecule of the soap beside it."""

from _p8_09 import BACK, FULL, GRAIN, GREY, OILEDGE, figure, length, math, page, polar, random, rect, says, soap, tint, words

A, HOLE = 4.74, 4.0                          # nm: from middle to middle, and the width of a hole
K = 0.5                                      # cm for one nanometre
assert round(math.sqrt(3) / 2 * A ** 2, 1) == 19.5 and round(math.pi * (HOLE / 2) ** 2 / (math.sqrt(3) / 2 * A ** 2), 2) == 0.65
assert round(length(16), 2) == 2.17


@figure("p8-09-holes-in-a-honeycomb", size=(FULL, 2.75), kind="drawing",
        alt="Round holes in a honeycomb, seen from the end, with thin grey walls that have no pattern. A hole is 4.0 nanometres wide, and from middle to middle it is 4.74. "
            "Beside it at the same scale one soap molecule with 16 carbons, whose tail is 2.17 nanometres long, and a bar of 5 nanometres.")
def holes(c):
    page(c, FULL, 2.75)
    x0, y0, x1, y1 = 0.2, 0.55, 8.0, 6.55
    rect(c, x0, y0, x1, y1, None, 0, tint(GRAIN, 0.55), BACK)
    s = A * K
    mid = [(x0 + 1.55 + s * (i + 0.5 * (j % 2)), y0 + 0.95 + s * math.sqrt(3) / 2 * j) for j in range(-1, 4) for i in range(-1, 4)]
    rnd = random.Random(8)
    for _ in range(2600):
        p = (rnd.uniform(x0 + 0.04, x1 - 0.04), rnd.uniform(y0 + 0.04, y1 - 0.04))
        if all(math.dist(p, m) > HOLE * K / 2 + 0.05 for m in mid):
            c.circle(p, 0.032, color=None, fill=GREY, layer=BACK)
    for m in mid:
        pts = [polar(m, 5 * k, HOLE * K / 2) for k in range(73)]
        part = [(min(max(x, x0), x1), min(max(y, y0), y1)) for x, y in pts]
        if any(a == b for a, b in zip(pts, part, strict=True)):
            c.path(part, closed=True, color="ink", width=0.7, fill="white")
    rect(c, x0, y0, x1, y1, "ink", 1.0)
    a = next(m for m in mid if x0 + 1.2 < m[0] < x0 + 3.5 and y0 + 2 < m[1] < y0 + 4)
    b = (a[0] + s, a[1])
    c.path([(a[0] - HOLE * K / 2, a[1]), (a[0] + HOLE * K / 2, a[1])], arrow="<->", width=1.1)
    words(c, a[0], a[1] + 0.27, "4.0 nm")
    e, f = polar(b, 60, 0), polar(b, 60, s)
    c.path([e, f], arrow="<->", width=1.1)
    c.circle(e, 0.05, fill="ink")
    c.circle(f, 0.05, fill="ink")
    words(c, e[0] + 0.1, e[1] - 0.3, "4.74 nm")
    words(c, 8.45, 6.1, "one molecule of the soap,", pos="right")
    words(c, 8.45, 5.7, "at the same scale", pos="right")
    soap(c, (8.75, 4.9), 0, 1, length(16) * K, 0.14, corners=16, swing=0.05, width=1.4)
    c.path([(8.9, 4.5), (8.9 + length(16) * K, 4.5)], arrow="<->", color=OILEDGE, width=0.9)
    words(c, 8.45, 4.1, "tail with 16 carbons: 2.17 nm", pos="right", colour=OILEDGE)
    words(c, 8.45, 3.1, ["Two tails are as long", "as a hole is wide."], pos="right")
    c.segment((8.5, 1.6), (8.5 + 5 * K, 1.6), width=2.4)
    words(c, 8.5 + 2.5 * K, 1.9, "5 nm")
    says(c, 13.2, 0.25, "drawn to scale from measured sizes")
