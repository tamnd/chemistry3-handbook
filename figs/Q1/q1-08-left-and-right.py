"""Q1, Chapter 8, fig:hli-left-and-right. Two electrons at the same distance from the nucleus: on the same side, and opposite."""

from _q1_08 import B12, INK, NEAR, SQUARE, cloud, electron, math, nucleus, page, text

from chb.figlib import figure

H = 2.7
AT = 0.593                                                        # bohr
SCALE = 2.6


@figure("q1-08-left-and-right", size=(NEAR, H), kind="drawing",
        alt="Two round clouds with a nucleus in the middle. Left, both electrons are close together on the right side of the nucleus. Right, they are at the same distance from it but on opposite sides. "
            "Below: a product gives both pictures the chance 1, and in the atom the right one has the chance 2.")
def sides(c):
    page(c, NEAR, H)
    y = 4.45
    chance = []
    for x, turns in ((4.6, (8, -8)), (9.9, (0, 180))):
        cloud(c, x, y, 1.85, SCALE, far=0.06, dark=0.5)
        c.circle((x, y), AT * SCALE, n=100, color=SQUARE, width=0.7, dash="dashed")
        nucleus(c, x, y)
        for t in turns:
            electron(c, x + AT * SCALE * math.cos(math.radians(t)), y + AT * SCALE * math.sin(math.radians(t)), 0.19)
        chance.append((1 + B12 * 2 * AT * abs(math.sin(math.radians((turns[0] - turns[1]) / 2)))) ** 2)
    assert 1.7 < chance[1] / chance[0] < 2.1
    text(c, 0.2, 1.35, "chance in a product", INK, "right", gap=0)
    text(c, 0.2, 0.6, "chance in the atom", INK, "right", gap=0)
    for x, a, b in ((4.6, "1", "1"), (9.9, "1", "about 2")):
        text(c, x, 1.35, a, INK)
        text(c, x, 0.6, b, INK)
