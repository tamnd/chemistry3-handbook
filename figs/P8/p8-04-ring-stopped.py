from _p8_04 import ATTRACT, COAT, EDGE, FULL, GREY, MARK, SEAT, WOOD, body, figure, math, page, quad, random, smooth, words

COLOURS = "real"


@figure("p8-04-ring-stopped", size=(FULL, 1.5), kind="particles",
        alt="Two drops on a table, cut from the side. In the left drop the tension is low at the rim and high at the top. The surface runs from "
            "the rim to the top, and then the water goes down in the middle, with round grains spread over the whole drop. In the right "
            "drop long grains lie in a net along the surface, and none is at the rim.")
def stopped(c):
    page(c, FULL, 1.5)
    rnd = random.Random(7)
    w, h, y = 2.75, 1.9, 1.0
    for x in (3.5, 10.1):
        quad(c, x - 3.15, y - 0.35, x + 3.15, y, WOOD, 0.55)
        body(c, [(x + w * (i / 40 - 1), y + h * (1 - (i / 40 - 1) ** 2)) for i in range(81)])
    x = 3.5
    for s in (-1, 1):
        def at(q, d, s=s):
            """A place at the share q of the way to the rim, d below the surface."""
            return (x + s * w * q, y + h * (1 - q * q) - d)

        c.path([at(0.86 - 0.62 * i / 20, 0.22) for i in range(21)], color=SEAT, width=2.0)
        c.arrow(at(0.26, 0.215), at(0.13, 0.2), color=SEAT, width=2.0)
        c.path(smooth([at(0.06, 0.45), (x + s * 0.2, y + 0.7), (x + s * 0.6, y + 0.3), (x + s * 1.3, y + 0.25)]), color=EDGE, width=1.2, dash="dashed")
        c.arrow((x + s * 1.3, y + 0.25), (x + s * 1.65, y + 0.27), color=EDGE, width=1.2)
    for i in range(22):
        q = -0.9 + 1.8 * i / 21
        c.circle((x + w * q, y + 0.1 + rnd.uniform(0.0, 0.8) * max(0.0, h * (1 - q * q) - 0.3)), 0.08, fill=COAT, color="white", width=0.4, layer=MARK)
    words(c, x, y + h + 0.35, "high tension", colour=ATTRACT)
    words(c, 0.1, y + 1.5, "low tension", pos="right", colour=ATTRACT)
    c.segment((0.75, y + 1.28), (0.85, y + 0.22), color=GREY, width=0.7)
    words(c, x, 0.3, "the surface runs back to the middle", colour=GREY)
    x = 10.1
    for i in range(34):
        q = -0.8 + 1.6 * (i + 0.5) / 34
        px, py = x + w * q, y + h * (1 - q * q) - 0.27 - 0.13 * (i % 3)
        lean = math.degrees(math.atan2(-2 * h * q, w)) + (28, -30, 8)[i % 3] + rnd.uniform(-8, 8)
        a, b = math.radians(lean), 0.21
        c.segment((px - b * math.cos(a), py - b * math.sin(a)), (px + b * math.cos(a), py + b * math.sin(a)), color=COAT, width=2.6, layer=MARK)
    words(c, x, y + h + 0.35, "long grains catch each other")
    words(c, x, 0.3, "they stay at the surface", colour=GREY)
