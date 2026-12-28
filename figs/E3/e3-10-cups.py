"""E3, Chapter 10: the two cups of the lab, and why oil in a mayonnaise is not dissolved."""

from _e3_10 import (
    FAT,
    FAT_LIGHT,
    FULL,
    GREY,
    INK,
    OIL,
    PLATE,
    PROTEIN,
    SEA,
    cross,
    crowd,
    figure,
    math,
    oil,
    page,
    random,
    sea,
    words,
)

CLOUD, MUSTARD = "#F6EFD0", "#E9DDAA"


def cup(c, x, y, w, h, layers):
    """A clear plastic cup with its middle on (x, y); layers are (height, fill, sizes of drops) from below."""
    def half(v):
        return w / 2 * (0.84 + 0.16 * v / h)
    v = 0.0
    for k, (high, fill, drops) in enumerate(layers):
        a, b = half(v), half(v + high)
        c.polygon([(x - a, y + v), (x + a, y + v), (x + b, y + v + high), (x - b, y + v + high)], fill=fill, color=None, layer=PLATE)
        if drops:
            for p, q, r in crowd((x - a, y + v, x + a, y + v + high), drops, 0.02, 3 + k):
                c.circle((p, q), r, n=16, color=FAT, fill=FAT_LIGHT, width=0.6)
        c.segment((x - b, y + v + high), (x + b, y + v + high), color=GREY, width=0.7)
        v += high
    c.path([(x - half(h), y + h), (x - half(0), y), (x + half(0), y), (x + half(h), y + h)], color=INK, width=1.5)


@figure("e3-10-lab-two-cups", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three pairs of open clear cups, A without and B with mustard. Before stirring: a layer of clear oil of the height H on the water; the water of B is yellow with mustard. Right after: both cups are cloudy with many drops. "
            "Later: A has a layer of clear oil on top, of the height h, a thin cloudy layer and water; B has a cloudy layer on top and cloudy water below, and no clear oil.")
def two_cups(c):
    page(c, FULL, 3.0)
    w, h, y = 1.75, 3.6, 1.35
    fine, some = [0.06] * 60, [0.07] * 11
    sets = (
        ("before stirring", [(1.3, SEA, None), (1.3, OIL, None)], [(1.3, MUSTARD, None), (1.3, OIL, None)]),
        ("right after it", [(2.6, CLOUD, [0.09] * 42)], [(2.6, CLOUD, fine)]),
        ("later", [(1.2, SEA, None), (0.45, CLOUD, some), (0.95, OIL, None)], [(1.15, MUSTARD, None), (1.45, CLOUD, fine)]),
    )
    for k, (name, a, b) in enumerate(sets):
        x = 0.25 + 4.5 * k
        assert abs(sum(q[0] for q in a) - 2.6) < 1e-9 and abs(sum(q[0] for q in b) - 2.6) < 1e-9
        cup(c, x + 1.0, y, w, h, a)
        cup(c, x + 2.95, y, w, h, b)
        words(c, x + 1.0, 0.95, "A")
        words(c, x + 2.95, 0.95, "B")
        words(c, x + 1.98, 0.4, name)
    for x, low, high, name in ((0.25, 1.3, 2.6, "$H$"), (9.25, 1.65, 2.6, "$h$")):
        c.segment((x - 0.02, y + low), (x - 0.02, y + high), color=PROTEIN, width=1.2, arrow="<->")
        words(c, x + 1.0, y + (low + high) / 2, name, color=PROTEIN)
    words(c, 1.25, 5.95, "clear oil")
    c.segment((1.25, 5.7), (1.25, y + 2.3), color=GREY, width=0.7)
    words(c, 7.45, 5.95, "cloudy: oil in drops")
    c.segment((7.45, 5.7), (7.6, y + 2.2), color=GREY, width=0.7)
    words(c, 11.9, 5.95, "cloudy, not clear")
    c.segment((12.0, 5.7), (12.2, y + 2.2), color=GREY, width=0.7)
    words(c, 6.73, 6.95, "LAB, do not eat, do not drink", color=PROTEIN)


def fat_molecule(c, x, y, turn, size=0.62):
    """A molecule of a fat: three chains on one short piece."""
    u, v = math.cos(turn), math.sin(turn)
    for s in (-1, 0, 1):
        pts = [(x + s * 0.13 * -v + size * t * u - 0.03 * (k % 2) * v, y + s * 0.13 * u + size * t * v + 0.03 * (k % 2) * u) for k, t in enumerate([j / 6 for j in range(7)])]
        c.path(pts, color=FAT, width=1.3)
    c.segment((x + 0.15 * v, y - 0.15 * u), (x - 0.15 * v, y + 0.15 * u), color="#713F12", width=2.0)


@figure("e3-10-error-oil-dissolves", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left, crossed out: single molecules of fat, each with three chains, spread in water, with a bar of 2 nanometres. Right: yellow drops with red skins in water, with a bar of 3 micrometres, 1500 times as long.")
def error(c):
    page(c, FULL, 2.7)
    left, right = (0.1, 1.35, 6.4, 5.6), (7.06, 1.35, 13.36, 5.6)
    sea(c, left)
    sea(c, right)
    rng = random.Random(4)
    for x, y, _ in crowd(left, [0.55] * 11, 0.1, 5):
        a = rng.uniform(0, 2 * math.pi)
        fat_molecule(c, x - 0.31 * math.cos(a), y - 0.31 * math.sin(a), a)
    cross(c, 3.25, 3.48, 1.7, 5.0)
    for x, y, r in crowd(right, [0.62] * 5 + [0.5] * 6 + [0.36] * 7, 0.05, 6):
        oil(c, x, y, r)
    words(c, 3.25, 6.1, "dissolved: single molecules")
    words(c, 10.21, 6.1, "drops with a skin, oil inside")
    c.segment((0.1, 0.8), (0.72, 0.8), color=INK, width=2.4)
    words(c, 0.87, 0.8, "2 nm", pos="right")
    c.segment((7.06, 0.8), (7.06 + 1.1, 0.8), color=INK, width=2.4)
    words(c, 8.31, 0.8, "3 µm, that is 1500 times 2 nm", pos="right")
    assert 3000 / 2 == 1500
