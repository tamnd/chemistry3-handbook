"""P8, Chapter 8: soap at the edge of something oily on skin, on wool and between grains of soil."""

import math

from _p8_08 import ATTRACT, BACK, FILL, FULL, GRAIN, MARK, OIL, OILEDGE, WATER, figure, page, polar, singles, soap, tint, words

W = 4.25


def room(c, k, title, say):
    x = 0.15 + k * (W + 0.2)
    c.path([(x, 1.0), (x + W, 1.0), (x + W, 5.75), (x, 5.75)], closed=True, color=None, fill=tint(WATER, 0.86), layer=BACK)
    words(c, x + W / 2, 6.15, title)
    words(c, x + W / 2, 0.55, say, colour="mutedtext")
    return x


def grain(c, p, r, seed, colour=GRAIN):
    pts = [polar(p, 40 * j, r * (0.9 + 0.2 * ((j * seed * 0.37) % 1))) for j in range(9)]
    c.path(pts, closed=True, color="#4B5563", width=0.9, fill=tint(colour, 0.35), layer=MARK)


@figure("p8-08-three-uses", size=(FULL, 2.65), kind="drawing",
        alt="Three pictures side by side, each with soap molecules whose tails are in something oily and whose heads are in water. Hands: a film of "
            "fat with grains of dirt on the skin. Wool: a round fibre with a coat of grease. Soil: oil that sits between grains, and water "
            "that streams through.")
def uses(c):
    page(c, FULL, 2.65)
    # hands
    x = room(c, 0, "hands", "fat that holds dirt")
    skin = [(x + W * k / 40, 2.0 + 0.16 * math.sin(k * 0.55)) for k in range(41)]
    c.path([(x, 1.0), *skin, (x + W, 1.0)], closed=True, color="#8A5A3C", width=1.1, fill="#EBC9B0", layer=FILL)
    film = [(x + W * k / 40, 2.75 + 0.1 * math.sin(k * 0.55 + 0.4)) for k in range(41)]
    c.path(skin + film[::-1], closed=True, color=OILEDGE, width=1.0, fill=tint(OIL, 0.45), layer=FILL)
    for j, (u, r) in enumerate(((0.75, 0.2), (1.95, 0.24), (3.2, 0.19))):
        grain(c, (x + u, 2.38), r, j + 2)
    for k in range(9):
        soap(c, (x + 0.3 + 0.455 * k, 2.92 + 0.08 * math.sin((0.3 + 0.455 * k) / W * 22 + 0.4)), 270, -1, 0.42, 0.12, swing=0.03, colour=OILEDGE)
    singles(c, [(x + 1.0, 4.0, 60), (x + 2.6, 4.6, 200), (x + 3.4, 3.9, 110)], length=0.6, r=0.12)
    # wool
    x = room(c, 1, "wool", "a coat of grease")
    m = (x + W / 2, 3.35)
    c.circle(m, 1.35, fill=tint(OIL, 0.45), color=OILEDGE, width=1.1, layer=FILL)
    c.circle(m, 0.85, fill="#EFE7DA", color="#7C6F5B", width=1.2, layer=FILL)
    words(c, m[0], m[1], "fibre")
    for k in range(16):
        a = 360 * k / 16
        soap(c, polar(m, a, 1.44), a + 180, -1, 0.38, 0.12, swing=0.03, colour=OILEDGE)
    singles(c, [(x + 0.35, 5.2, 330), (x + 3.7, 1.35, 110)], length=0.6, r=0.12)
    # soil
    x = room(c, 2, "soil", "oil between grains")
    for j, (u, v, r) in enumerate(((0.85, 1.85, 0.72), (2.35, 1.75, 0.62), (3.55, 1.95, 0.6), (0.75, 4.85, 0.7), (2.25, 5.0, 0.62), (3.6, 4.8, 0.66))):
        c.path([polar((x + u, v), 30 * i + 7 * j, r * (0.92 + 0.13 * ((i * 0.618 + j * 0.3) % 1))) for i in range(12)], closed=True,
               color="#6B5B45", width=1.1, fill="#CDBD9F", layer=FILL)
    m = (x + 1.65, 3.4)
    c.path([(m[0] + 0.98 * math.cos(math.radians(a)), m[1] + 0.52 * math.sin(math.radians(a))) for a in range(0, 360, 10)], closed=True,
           color=OILEDGE, width=1.1, fill=tint(OIL, 0.45), layer=FILL)
    for a in range(0, 360, 36):
        p = (m[0] + 1.08 * math.cos(math.radians(a)), m[1] + 0.62 * math.sin(math.radians(a)))
        soap(c, p, math.degrees(math.atan2(m[1] - p[1], m[0] - p[0])), -1, 0.36, 0.12, swing=0.03, colour=OILEDGE)
    c.segment((x + 2.95, 3.4), (x + 4.1, 3.4), color=ATTRACT, width=2.4, arrow="->")
