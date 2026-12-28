import random

from _p8 import ATTRACT, EDGE, METAL, STRUT, WATER, ball, page, smooth, tint

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"


@figure("p8-01-film-has-two-faces", size=(FULL, 2.9), kind="particles",
        alt="A film cut through from the side: a wide band full of water molecules with an edge at the front and an edge at the back. "
            "Below it the round cross section of a wire. From the wire one arrow goes up along each edge.")
def two_faces(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 5.0, 8.4, 1.75, 7.1
    m = (x0 + x1) / 2
    left = smooth([(x0, y1), (x0, 3.2), (x0, y0 + 0.3), (x0 + 0.25, 1.35), (x0 + 0.75, 1.02), (m - 0.42, 1.12)])
    right = [(2 * m - x, y) for x, y in left]
    c.path([*left, *reversed(right)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    rnd = random.Random(8)
    done = []
    while len(done) < 62:
        p = (rnd.uniform(x0 + 0.22, x1 - 0.22), rnd.uniform(2.35, y1 - 0.2))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.4 ** 2 for q in done):
            done.append(p)
            ball(c, *p, 0.17, WATER, 0.6, edge=EDGE)
    for side in (left, right):
        c.path(side, color=EDGE, width=1.8)
    c.circle((m, 1.35), 0.48, color="ink", width=1.4, fill=tint(METAL, 0.35), layer=MARK)
    for x, side in ((x0 - 0.3, "left"), (x1 + 0.3, "right")):
        c.arrow((x, 1.75), (x, 3.75), color=ATTRACT, width=1.8)
        c.text((x, 2.9), STRUT + "pull $\\gamma L$", pos=side, color=ATTRACT, gap=4)
    c.text((x0 - 0.3, 6.3), STRUT + "front face", pos="left", gap=2)
    c.text((x1 + 0.3, 6.3), STRUT + "back face", pos="right", gap=2)
    c.text((x1 + 0.3, 4.9), STRUT + "water between them", pos="right", color="mutedtext", gap=2)
    c.segment((m + 0.5, 1.2), (9.2, 0.75), color="muted", width=0.5)
    c.text((9.2, 0.75), STRUT + "wire, seen from its end", pos="right", gap=2)


