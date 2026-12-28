"""E3, Chapter 10: the four ways in which an emulsion ends, and milk before and after the press."""

from _e3_10 import (
    FAT,
    FAT_LIGHT,
    FULL,
    GREY,
    INK,
    PALE,
    PLATE,
    PROTEIN,
    SEA,
    crowd,
    figure,
    math,
    oil,
    page,
    random,
    sea,
    way,
    words,
    zigzag,
)


def panel(c, x, wide, low, high):
    sea(c, (x, low, x + wide, high))


@figure("e3-10-four-ways-to-fall-apart", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Four boxes of blue water with yellow drops that have red skins. Rise: all drops are in the upper part, with arrows up. Stick: drops hang together in two clusters, each with its whole skin. "
            "Join: two drops run together to one with a waist, and a large drop beside them. Feed: small drops get smaller, arrows go from them to a large one, and no drop touches another.")
def four_ways(c):
    page(c, FULL, 2.75)
    wide, low, high = 3.1, 1.5, 6.0
    xs = [0.1 + 3.38 * k for k in range(4)]
    for x, name, a, b in zip(xs, ("Rise", "Stick", "Join", "Feed"), ("the drops move up,", "they hang together,", "two drops become", "small ones shrink,"), ("each for itself", "skins are whole", "one", "large ones grow"), strict=True):
        panel(c, x, wide, low, high)
        words(c, x + wide / 2, 6.45, name)
        words(c, x + wide / 2, 0.95, a)
        words(c, x + wide / 2, 0.5, b)
    for u, v, r in crowd((0, 2.4, wide, 4.5), [0.26] * 12, 0.05, 4):
        oil(c, xs[0] + u, low + v, r)
    for u in (0.6, 1.55, 2.5):
        way(c, (xs[0] + u, low + 0.5), (xs[0] + u, low + 1.8))
    r = 0.265
    for u, v, places in ((0.55, 1.05, ((0, 0), (1, 0), (0.5, 0.87), (1.5, 0.87), (1, 1.73), (2, 0))), (1.35, 2.95, ((0, 0), (1, 0), (0.5, 0.87), (1.5, 0.87), (2, 0), (2.5, 0.87)))):
        for a, b in places:
            oil(c, xs[1] + u + 2.12 * r * a, low + v + 2.12 * r * b, r)
    # two drops that run into each other: the outline has a waist, and the skin is open there
    x, y, r = xs[2] + 0.95, low + 3.2, 0.42
    half = 0.36
    turn = math.acos(half / r)
    left = [(x - half + r * math.cos(t), y + r * math.sin(t)) for t in [turn + (2 * math.pi - 2 * turn) * k / 40 for k in range(41)]]
    right = [(x + half + r * math.cos(t), y + r * math.sin(t)) for t in [math.pi + turn + (2 * math.pi - 2 * turn) * k / 40 for k in range(41)]]
    c.polygon(left + right, color=PROTEIN, fill=FAT_LIGHT, width=1.8)
    oil(c, xs[2] + 2.45, low + 3.75, 0.42)
    oil(c, xs[2] + 0.65, low + 0.7, 0.42)
    big = 0.42 * 2 ** (1 / 3)
    oil(c, xs[2] + 2.2, low + 1.45, big)
    way(c, (xs[2] + 1.2, low + 2.62), (xs[2] + 1.78, low + 2.02))
    x, y = xs[3] + 1.55, low + 2.25
    oil(c, x, y, 0.72)
    for a, r in ((20, 0.13), (75, 0.17), (130, 0.12), (185, 0.16), (240, 0.13), (300, 0.17)):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        far = 1.3 if abs(u) > 0.7 else 1.72
        oil(c, x + far * u, y + far * v, r)
        c.arrow((x + (far - r - 0.07) * u, y + (far - r - 0.07) * v), (x + 0.79 * u, y + 0.79 * v), color=INK, width=1.0)


@figure("e3-10-small-feeds-large", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="In blue water a small yellow drop on the left and a large one on the right, both with whole red skins. Single zigzag molecules of fat cross the water from the small drop to the large one. The small drop has the words: higher pressure. The large one: lower pressure.")
def feeds(c):
    page(c, FULL, 2.3)
    sea(c, (0.1, 0.1, 13.36, 5.7))
    oil(c, 2.0, 3.0, 0.62, width=2.6)
    oil(c, 10.7, 3.0, 1.75, width=2.6)
    for x, y in ((3.35, 3.35), (4.5, 2.75), (5.6, 3.3), (6.7, 2.7), (7.8, 3.25)):
        zigzag(c, x, y, 0.62, width=2.0)
    for x in (2.95, 5.05, 7.25):
        way(c, (x, 1.95), (x + 1.4, 1.95))
    for x, y in ((1.6, 3.15), (2.05, 2.75), (2.35, 3.2)):
        zigzag(c, x, y, 0.4, width=1.3)
    rng = random.Random(3)
    for k in range(5):
        for j in range(5):
            u, v = 9.6 + 0.55 * k + rng.uniform(-0.06, 0.06), 2.0 + 0.5 * j + rng.uniform(-0.06, 0.06)
            if math.hypot(u - 10.7, v - 3.0) < 1.4:
                zigzag(c, u, v, 0.4, width=1.3)
    words(c, 2.0, 5.2, "small drop:")
    words(c, 2.0, 4.76, "higher pressure")
    words(c, 10.7, 5.2, "large drop: lower pressure")
    words(c, 5.95, 4.4, "single molecules cross the water")
    words(c, 5.95, 0.75, "no skin is torn, and no drop has touched another")


@figure("e3-10-milk-before-and-after", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two boxes at one scale with a bar of 3 micrometres. Before: three yellow drops of 3 micrometres. After: 169 drops of 0.4 micrometres that cover the same area on the paper. "
            "Beside them one small drop enlarged: a dark piece of the old skin covers a small part of it, and red balls of protein sit on the rest.")
def milk(c):
    page(c, FULL, 2.6)
    scale = 0.27                                                    # cm for one micrometre
    R, r = 1.5 * scale, 0.2 * scale
    n = round(3 * (R / r) ** 2)
    assert abs(n * r * r / (3 * R * R) - 1) < 0.01
    box = (0.0, 0.0, 4.5, 4.1)
    for x, name, sizes, seed in ((0.1, "before the press", [R] * 3, 11), (4.85, "after it", [r] * n, 2)):
        sea(c, (x, 1.35, x + 4.5, 5.45))
        for u, v, s in crowd(box, sizes, 0.03, seed):
            if s > 0.2:
                oil(c, x + u, 1.35 + v, s, width=1.8)
            else:
                c.circle((x + u, 1.35 + v), s, n=16, color=PROTEIN, fill=FAT_LIGHT, width=0.7)
        words(c, x + 2.25, 5.95, name)
    words(c, 2.35, 0.95, "drops of 3 µm")
    words(c, 7.1, 0.95, "drops of 0.4 µm, the same fat")
    c.segment((0.1, 0.4), (0.1 + 3 * scale, 0.4), color=INK, width=2.4)
    words(c, 0.1 + 3 * scale + 0.15, 0.4, "3 µm", pos="right")
    x, y, big = 11.55, 3.4, 1.0
    sea(c, (9.75, 1.35, 13.36, 5.45), PALE)
    c.circle((x, y), big, color=FAT, fill=FAT_LIGHT, width=0.9)
    share = 360 * 0.4 / 3                                           # the old skins cover this part of the new area
    c.arc((x, y), big + 0.06, 90 - share / 2, 90 + share / 2, n=24, color=INK, width=4.0)
    m = 11
    for k in range(m):
        a = math.radians(90 + share / 2 + (360 - share) * (k + 0.5) / m)
        c.circle((x + (big + 0.17) * math.cos(a), y + (big + 0.17) * math.sin(a)), 0.2, color=PROTEIN, fill="#F9D5DD", width=1.0)
    words(c, x, 4.95, "old skin")
    words(c, x, 1.75, "protein of the milk")
    words(c, x, 5.95, "one of them, near")
    c.segment((8.9, 4.0), (9.75, 5.45), color=GREY, width=0.6)
    c.segment((8.9, 3.9), (9.75, 1.35), color=GREY, width=0.6)


@figure("e3-10-check-which-jar", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four jars. At the start: 24 equal small drops spread out in water. A: 24 drops of the same size, all in the upper part. B: a few larger drops, and a layer of clear yellow oil on top. "
            "C: a few large drops and many that are smaller than at the start, spread out, none touching.")
def jars(c):
    page(c, FULL, 2.6)
    wide, low, high = 2.6, 1.0, 5.0
    r = 0.15
    # the same oil in each jar, counted as balls: n r^3
    whole = 24 * r**3
    large = 0.24
    clear = whole - 4 * large**3
    small, grown = 0.09, ((whole - 16 * 0.09**3) / 3) ** (1 / 3)
    assert clear > 0 and small < r < grown
    sets = (("at the start", (0, 0, wide, 3.6), [r] * 24, 3), ("A", (0, 1.75, wide, 3.78), [r] * 24, 5), ("B", (0, 0.2, wide, 2.9), [large] * 4, 6), ("C", (0, 0, wide, 3.6), [grown] * 3 + [small] * 16, 8))
    for k, (name, box, sizes, seed) in enumerate(sets):
        x = 0.35 + 3.4 * k
        c.polygon([(x, low), (x + wide, low), (x + wide, low + 3.8), (x, low + 3.8)], fill=SEA, color=None, layer=PLATE)
        if name == "B":
            c.polygon([(x, low + 3.0), (x + wide, low + 3.0), (x + wide, low + 3.8), (x, low + 3.8)], fill="#FBE28A", color=None, layer=PLATE)
            c.segment((x, low + 3.0), (x + wide, low + 3.0), color=FAT, width=0.8)
        c.segment((x, low + 3.8), (x + wide, low + 3.8), color=GREY, width=0.8)
        for u, v, s in crowd(box, sizes, 0.03, seed):
            oil(c, x + u, low + v, s, width=1.4)
        c.path([(x, high + 0.3), (x, low), (x + wide, low), (x + wide, high + 0.3)], color=INK, width=1.5)
        c.rounded_rect(x - 0.06, high + 0.3, x + wide + 0.06, high + 0.62, 0.06, color=INK, fill="#9CA3AF", width=1.0)
        words(c, x + wide / 2, 0.5, name)
