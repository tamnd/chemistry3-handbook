"""P8, Chapter 9: a full ball, and one that is too large and has a hole."""

from _p8_09 import BACK, EDGE, FULL, OIL, WRONG, cross, cut, figure, hook, page, panel, polar, pool, tint, words


@figure("p8-09-ball-limit", size=(FULL, 2.55), kind="drawing",
        alt="Left: a ball with the radius of one tail. The tails reach the middle. Right: a ball with a larger radius, the same tails, and "
            "an empty hole in the middle, with a cross. No tail reaches it.")
def limit(c):
    page(c, FULL, 2.55)
    panel(c, 0.15, 0.15, 6.55, 6.3, "radius as long as a tail")
    panel(c, 6.9, 0.15, 13.3, 6.3, "radius larger than a tail")
    for x0, x1 in ((0.25, 6.45), (7.0, 13.2)):
        pool(c, x0, 0.95, x1, 5.75, skin=False, light=0.88)
    a, b = (3.35, 3.35), (10.1, 3.35)
    c.circle(a, 1.35, color=None, fill=tint(OIL, 0.86), layer=BACK)
    cut(c, a, 18, length=1.18, r=0.16, core=0.06)
    c.circle(b, 1.95, color=None, fill=tint(OIL, 0.86), layer=BACK)
    c.circle(b, 0.72, color=WRONG, width=1.2, fill="white", dash="dashed")
    cut(c, b, 26, length=1.18, r=0.16, core=0.74)
    words(c, b[0], b[1], "nothing", colour=WRONG)
    p = polar(a, -30, 1.4)
    c.path([a, p], arrow="<->", color="ink", width=1.4, layer=4)
    c.circle((3.85, 2.55), 0.2, color=None, fill="white", layer=4)
    words(c, 3.85, 2.55, "$l$")
    hook(c, 0.65, 0.58, 0.2)
    words(c, 1.0, 0.55, "each place is full of tails", pos="right")
    cross(c, 7.4, 0.55, 0.16)
    words(c, 7.75, 0.55, "no tail gets to the middle", pos="right")
    words(c, 5.75, 5.4, "water", colour=EDGE)
    words(c, 12.5, 5.4, "water", colour=EDGE)
