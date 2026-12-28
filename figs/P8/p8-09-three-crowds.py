"""P8, Chapter 9: balls in a cubic pile, rods in a honeycomb and sheets in a stack."""

from _p8_09 import BACK, EDGE, FULL, HEAD, OIL, WATER, bead, figure, math, page, panel, polar, tint, words


def rods(c, x, y):
    """Rods that go to the back, the far ones first, each with its cut end in front."""
    r, s, dx, dy = 0.3, 0.72, 1.05, 0.8
    a = math.degrees(math.atan2(dy, dx)) + 90
    ends = [(x + s * (i + 0.5 * (j % 2)), y + s * math.sqrt(3) / 2 * j) for j in reversed(range(4)) for i in reversed(range(3))]
    for p in ends:
        q = (p[0] + dx, p[1] + dy)
        c.path([polar(p, a, r), polar(q, a, r), *[polar(q, a - 15 * k, r) for k in range(13)], polar(p, a + 180, r)], closed=True, color=HEAD, width=1.2,
               fill=tint(HEAD, 0.6))
    for p in ends:
        bead(c, p, r)


@figure("p8-09-three-crowds", size=(FULL, 2.6), kind="three-views",
        alt="Three panels. A pile of balls in rows above one another. Rods side by side, whose cut ends form a honeycomb. Four flat sheets, "
            "one above the other. Between all of them is blue water.")
def crowds(c):
    page(c, FULL, 2.6)
    for k, (t, s) in enumerate((("balls", "a cubic pile"), ("rods", "a honeycomb"), ("sheets", "a stack"))):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.15, x + 4.25, 6.45, t)
        words(c, x + 2.12, 0.55, s, colour="mutedtext")
    s, dx, dy = 0.86, 0.42, 0.36
    x, y = 0.75, 1.45
    c.path([(x - 0.4, y - 0.4), (x + 3 * s - 0.05, y - 0.4), (x + 3 * s + 2 * dx - 0.05, y - 0.4 + 2 * dy), (x + 3 * s + 2 * dx - 0.05, y + 3 * s + 2 * dy - 0.05),
            (x + 2 * dx - 0.4, y + 3 * s + 2 * dy - 0.05), (x - 0.4, y + 3 * s - 0.05)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    for k in reversed(range(3)):
        for j in range(4):
            for i in range(4):
                p = (x + s * i * 0.92 + dx * k, y + s * j * 0.92 + dy * k)
                c.circle(p, 0.3, color=HEAD, width=1.8, fill=tint(OIL, 0.35 if k == 0 else 0.6))
    x, y = 5.3, 1.6
    c.rounded_rect(4.85, 1.1, 8.65, 5.25, 0.1, color=None, width=0, fill=tint(WATER, 0.8), layer=BACK)
    rods(c, x, y)
    x0, x1, dx, dy = 9.3, 12.1, 0.85, 0.7
    for j in range(4):
        y = 1.35 + 0.88 * j
        if j < 3:
            c.path([(x0, y + 0.4), (x1, y + 0.4), (x1, y + 0.88), (x0, y + 0.88)], closed=True, color=None, fill=tint(WATER, 0.72))
            c.path([(x1, y + 0.4), (x1 + dx, y + 0.4 + dy), (x1 + dx, y + 0.88 + dy), (x1, y + 0.88)], closed=True, color=None, fill=tint(WATER, 0.6))
        c.path([(x0, y), (x1, y), (x1, y + 0.4), (x0, y + 0.4)], closed=True, color=HEAD, width=1.6, fill=tint(OIL, 0.35))
        c.path([(x1, y), (x1 + dx, y + dy), (x1 + dx, y + 0.4 + dy), (x1, y + 0.4)], closed=True, color=HEAD, width=1.6, fill=tint(OIL, 0.2))
        c.path([(x0, y + 0.4), (x1, y + 0.4), (x1 + dx, y + 0.4 + dy), (x0 + dx, y + 0.4 + dy)], closed=True, color=HEAD, width=1.6, fill=tint(HEAD, 0.6))
    words(c, 11.1, 5.6, "blue: water", colour=EDGE)
