"""Shared by the strips of Chapter 1 of S1: hot tea from the steel pot of the grandfather, and Teddy, who looks on."""

from _s1 import INK, PEOPLE, TEA, dense, drop, oval, pot, puddle, shadow, soft, steam, teddy, tube

TEA_EDGE, THIN_TEA = "#8A5216", "#DDB57E"
TOP = 1.75                                                  # the back edge of the table in a strip of this chapter


def pour(a, edge, x=0.0, y=2.0, s=0.62):
    """Hot tea runs into a pot whose opening is at (x, y). The hand and the blue sleeve are those of the grandfather,
    and his arm comes in at the right edge of the picture, `edge` in the units of a."""
    k = a.sub((x + 1.7, y + 0.72), s, turn=26, flip=True)
    a.shape(tube([(x + 0.32, y + 1.05), (x + 0.12, y + 0.8), (x + 0.03, y + 0.4), (x, y)], 0.2, 0.16), TEA, TEA_EDGE, 0.9)
    pot(k, "metal")
    v, h = PEOPLE["grandfather"], (x + 2.75, y + 2.3)
    a.shape([(h[0] + 0.1, h[1] - 0.24), (edge, h[1] + 0.1), (edge, h[1] + 0.85), (h[0] - 0.1, h[1] + 0.24)], v["top"])
    a.dot(h, 0.3, v["skin"], INK, 1.1)


def look_on(c, x, y, mood, s=0.4):
    """Teddy behind the table, for strip(behind=...): the table covers his legs."""
    return teddy(c, (x, y), s, left=(-1.3, 1.4), right=(1.3, 1.4), mood=mood, legs=False)


def after_tea(a, material):
    """The pot of a material after hot tea: four go wrong, and pottery and metal stay as they were."""
    if material == "chocolate":
        puddle(a, 2.5, TEA, TEA_EDGE, y=0.05)
        pot(a.sub(warp=soft(1.0)), material)
    elif material == "paper":
        puddle(a.sub((0.5, 0)), 2.0, TEA, TEA_EDGE, y=-0.1)
        pot(a.sub(warp=soft(0.25)), material, spots=[((-0.55, 0.45), 0.65), ((0.7, 0.4), 0.55), ((0.15, 0.8), 0.42)], hole=True)
    elif material == "wool":
        puddle(a, 2.4, TEA, TEA_EDGE, y=-0.02)
        pot(a, material)
        for q in ((-1.35, 0.55), (-0.9, 0.95), (-0.35, 0.45), (0.2, 0.85), (0.7, 0.4), (1.25, 0.8), (1.0, 1.35), (-0.3, 1.45)):
            drop(a, q, 0.15, TEA, TEA_EDGE)
    elif material == "ice":
        puddle(a, 2.4, THIN_TEA, TEA_EDGE)                 # tea and melted ice
        pot(a.sub((0, 0.03), 0.55), material)
    else:
        shadow(a, 1.9, 0.03)
        pot(a, material)
        steam(a, (2.35, 2.2), 2, 0.8)


def paper_spoon(a, k=0.0, seed=1):
    """The paper spoon of the lab, 4.4 units long, its scoop on the left. k from 0 (dry) to 1 (soft and hanging down)."""
    b = a.sub(warp=lambda x, y: (x, y - 0.42 * k * max(0.0, -x) ** 1.5))
    b.made(dense([(-2.2, 0.75), (2.2, 0.5), (2.2, 0.28), (-1.9, 0.0)], 0.2), "paper", -3, seed)
    b.shape(dense([(-2.2, 0.75), (2.2, 0.5), (2.0, 0.72), (-1.95, 1.02)], 0.2), "#E8ECF2", "#5B6472", 1.1)
    b.shape(dense([(-2.2, 0.75), (-1.95, 1.02), (-1.9, 0.0)], 0.2), "#FFFFFF", "#5B6472", 1.1)
    if k:
        for x in (-1.5, -1.0, -0.5):
            b.shape(oval((x, 0.35), 0.24, 0.17), "#C7B79A", None, opacity=0.7)


__all__ = ["TEA", "TEA_EDGE", "THIN_TEA", "TOP", "after_tea", "look_on", "paper_spoon", "pour"]
