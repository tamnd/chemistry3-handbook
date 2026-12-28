from _p8_04 import BACK, COAT, EDGE, FILL, FULL, GREY, MAIN, MARK, SKIN, WATER, figure, math, page, random, smooth, tint, words

COLOURS = "real"
F, H, CX, SKY = 5.3, 12.0, 6.7, 4.8                         # the eye is 12 m above the bank; F is its distance to the page


def at(x, z):
    """A place on the ground, x metres to the right and z metres away, on the page."""
    return CX + F * x / z, SKY - F * H / z


def oval(x, z, a, b, n=120):
    return [at(x + a * math.cos(2 * math.pi * i / n), z + b * math.sin(2 * math.pi * i / n)) for i in range(n)]


POND = (0, 57, 65, 40)                                       # middle, half width and half depth in metres
CALM = (-17, 42, 31, 21)
assert abs(math.pi * CALM[2] * CALM[3] - 2023) < 30          # half an acre


def inside(x, z, o, k=1.0):
    return ((x - o[0]) / (k * o[2])) ** 2 + ((z - o[1]) / (k * o[3])) ** 2 < 1


@figure("p8-04-opening-pond", size=(FULL, 2.6), kind="drawing",
        alt="A large pond in the open, seen from above the near bank. The water is full of short waves. In front, on the left, lies a "
            "wide patch without waves that mirrors the sky. At the bank before it stands a small man in a brown coat with a hat and a "
            "stick, who holds a little bottle over the water. Trees stand on the far bank, and grey clouds move in the wind.")
def opening(c):
    page(c, FULL, 2.6)
    w, top = 2.54 * FULL, 2.54 * 2.6
    c.path([(0, SKY), (w, SKY), (w, top), (0, top)], closed=True, color=None, fill="#E8EEF4", layer=BACK)
    c.path([(0, 0), (w, 0), (w, SKY), (0, SKY)], closed=True, color=None, fill="#DDE5CF", layer=BACK)
    for x, y, s in ((1.6, 5.95, 1.0), (4.9, 6.1, 0.8), (7.9, 5.95, 1.0)):
        for dx, dy, r in ((-0.6, 0, 0.22), (-0.2, 0.1, 0.3), (0.25, 0.08, 0.27), (0.65, 0, 0.2), (0.0, -0.08, 0.25)):
            c.circle((x + s * dx * 1.3, y + s * dy), s * r, color=None, fill="#CBD3DC", layer=BACK)
    rnd = random.Random(4)
    x = 0.2
    while x < w:
        r = rnd.uniform(0.13, 0.27)
        c.segment((x, SKY - 0.12), (x, SKY + r), color="#6B5136", width=1.0, layer=FILL)
        c.circle((x, SKY + 1.5 * r), r, color=None, fill=rnd.choice(["#7C9A6A", "#8AA878", "#6E8C5E"]), layer=FILL)
        c.circle((x + 0.6 * r, SKY + 1.2 * r), 0.8 * r, color=None, fill="#8AA878", layer=FILL)
        x += rnd.uniform(0.25, 0.75)
    c.path(oval(*POND), closed=True, color=EDGE, width=1.0, fill=tint(WATER, 0.55), layer=FILL)
    c.path(oval(*CALM), closed=True, color=None, fill=tint(WATER, 0.88), layer=FILL)
    z = 18.5
    while z < 95:                                            # rows of waves, each with its crest and its dark side
        step = 4.0 + 0.02 * z
        x = -70 + rnd.uniform(0, step)
        while x < 70:
            half = rnd.uniform(1.0, 1.6)
            if inside(x, z, POND, 0.95) and not inside(x, z, CALM, 1.06):
                p, q = at(x - half, z), at(x + half, z)
                h = 0.5 * F / z
                m = ((p[0] + q[0]) / 2, p[1] + h)
                c.path(smooth([p, m, q], 6), color=EDGE, width=min(1.2, 26 / z), layer=MAIN)
                c.path(smooth([(p[0] + 0.02, p[1] + 1.2 * h), (m[0], m[1] + 0.9 * h), (q[0], q[1] + 1.2 * h)], 6), color="white",
                       width=min(1.0, 20 / z), layer=MAIN)
            x += step * rnd.uniform(0.8, 1.2)
        z *= 1.055
    f = at(-13.5, 15.8)                                       # the man: 1.75 m tall at a distance of 15.8 m
    s = F * 1.75 / 15.8
    fx, fy = f[0], f[1]
    for dx in (-0.06, 0.07):
        c.segment((fx + dx, fy), (fx + 0.5 * dx, fy + 0.45 * s), color="#3F4650", width=2.0, layer=MARK)
    c.path([(fx - 0.17, fy + 0.3 * s), (fx + 0.17, fy + 0.3 * s), (fx + 0.11, fy + 0.8 * s), (fx - 0.1, fy + 0.8 * s)], closed=True,
           color=COAT, width=0.8, fill=COAT, layer=MARK)
    c.circle((fx + 0.01, fy + 0.89 * s), 0.075, color="#7A5A3C", width=0.5, fill=SKIN, layer=MARK)
    c.path([(fx - 0.16, fy + 0.96 * s), (fx + 0.17, fy + 0.96 * s), (fx + 0.0, fy + 1.07 * s)], closed=True, color="#2F3640", width=0.6,
           fill="#2F3640", layer=MARK)
    c.segment((fx + 0.08, fy + 0.74 * s), (fx + 0.33, fy + 0.68 * s), color=COAT, width=2.0, layer=MARK)
    c.segment((fx + 0.34, fy + 0.72 * s), (fx + 0.41, fy + 0.6 * s), color="#3E6B50", width=2.2, layer=MARK)
    c.segment((fx - 0.09, fy + 0.72 * s), (fx - 0.24, fy + 0.5 * s), color=COAT, width=1.8, layer=MARK)
    c.segment((fx - 0.24, fy + 0.55 * s), (fx - 0.28, fy), color="#6B5136", width=1.1, layer=MARK)
    words(c, *at(-13, 34), ["smooth"], colour=EDGE)
    c.arrow((10.9, 6.15), (12.7, 6.15), color=GREY, width=1.2)
    words(c, 10.8, 6.15, "wind", pos="left", colour=GREY)
