from _p8_04 import EDGE, FULL, GREY, MARK, OIL, OILEDGE, figure, math, page, pool, tint, words

COLOURS = "real"
R, N = 0.11, 3


@figure("p8-04-look-here-first", size=(0.9 * FULL, 1.75), kind="particles",
        alt="Left, a drop of oil made of 37 round molecules: 18 on the outside, and 19 inside, which are darker. Right, the same 37 "
            "molecules in one row on water. None of them is inside any more.")
def look(c):
    page(c, 0.9 * FULL, 1.75)
    inner = 0
    for i in range(-N, N + 1):
        for j in range(-N, N + 1):
            k = max(abs(i), abs(j), abs(i + j))
            if k <= N:
                inner += k < N
                p = (1.55 + 2 * R * (i + j / 2), 2.4 + R * math.sqrt(3) * j)
                c.circle(p, R, color=OILEDGE, width=0.8, fill=OIL if k < N else tint(OIL, 0.7), layer=MARK)
    assert inner == 19
    x0 = 3.86
    x1 = x0 + 2 * R * 37
    assert x1 < 2.54 * 0.9 * FULL - 0.05
    pool(c, 3.7, 0.9, 2.54 * 0.9 * FULL, 1.55)
    for i in range(37):
        c.circle((x0 + R * (2 * i + 1), 1.55 + R), R, color=OILEDGE, width=0.8, fill=tint(OIL, 0.7), layer=MARK)
    words(c, 1.55, 3.95, "a drop")
    words(c, 1.55, 0.75, ["19 inside,", "18 at the edge"])
    words(c, (x0 + x1) / 2, 2.35, "the same 37 as a film: all of them at the edge")
    words(c, 4.4, 1.2, "water", colour=EDGE)
    c.arrow((2.75, 2.4), (3.6, 1.95), color=GREY, width=1.2)
