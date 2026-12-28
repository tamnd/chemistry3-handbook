import math

from _p8 import EDGE, GREY, STRUT, WATER, page, shaded, tint

from chb.figlib import FULL, figure

COLOURS = "real"
PI = math.pi
R = (3 / (4 * PI)) ** (1 / 3)                    # a ball of the volume 1
BALL = 4 * PI * R ** 2


def tube(ratio):
    """Width and length of a cylinder of the volume 1, and its area: length = ratio times width."""
    d = (4 / (PI * ratio)) ** (1 / 3)
    return d, ratio * d, PI * d * d / 2 + PI * d * ratio * d


H = (3 / (2 * PI)) ** (1 / 3)
SIZES = {"half": 3 * PI * H * H / BALL, "cube": 6 / BALL, "can": tube(1)[2] / BALL, "rod": tube(10)[2] / BALL,
         "disc": tube(0.1)[2] / BALL}
for _name, _value in (("half", 1.191), ("cube", 1.241), ("can", 1.145), ("rod", 1.726), ("disc", 2.125)):
    assert abs(SIZES[_name] - _value) < 0.001


def lid(x, y, a, b, t0=0.0, t1=360.0):
    return [(x + a * math.cos(math.radians(t)), y + b * math.sin(math.radians(t)))
            for t in [t0 + (t1 - t0) * k / 60 for k in range(61)]]


def upright(c, x, y, d, h, flat=0.22):
    """A cylinder that stands on (x, y)."""
    a, b = d / 2, d / 2 * flat
    c.path([*lid(x, y, a, b, 180, 360), *lid(x, y + h, a, b, 0, 180)], closed=True, color=EDGE, width=1.0, fill=tint(WATER, 0.5))
    c.path(lid(x, y + h, a, b), closed=True, color=EDGE, width=1.0, fill=tint(WATER, 0.8))


@figure("p8-01-same-volume-six-shapes", size=(FULL, 2.9), kind="drawing",
        alt="Six bodies of the same volume with their surface compared with the ball: ball 1, a cylinder as high as it is wide 1.14, "
            "half a ball 1.19, cube 1.24, a rod ten times as long as wide 1.73, a disc ten times as wide as thick 2.13.")
def six_shapes(c):
    page(c, FULL, 2.9)
    s = 1.3
    shaded(c, 1.5, 5.6, s * R, WATER, EDGE)
    d, h, _ = tube(1)
    upright(c, 5.1, 4.9, s * d, s * h)
    a = s * H
    c.path([*lid(8.5, 5.0, a, 0.22 * a, 180, 360), *lid(8.5, 5.0, a, a, 0, 180)], closed=True, color=EDGE, width=1.0,
           fill=tint(WATER, 0.5))
    c.path(lid(8.5, 5.0, a, 0.22 * a, 0, 180), color=EDGE, width=0.5, dash="dotted")
    x, y, k = 11.1, 4.75, 0.38
    for pts, light in (([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], 0.5),
                       ([(x, y + s), (x + s, y + s), (x + s * (1 + k), y + s * (1 + 0.6 * k)), (x + s * k, y + s * (1 + 0.6 * k))], 0.8),
                       ([(x + s, y), (x + s * (1 + k), y + 0.6 * k * s), (x + s * (1 + k), y + s * (1 + 0.6 * k)), (x + s, y + s)], 0.3)):
        c.path(pts, closed=True, color=EDGE, width=1.0, fill=tint(WATER, light))
    d, h, _ = tube(10)
    w, r, x0 = s * h, s * d / 2, 0.6
    c.path([*lid(x0, 1.6, 0.25 * r, r, 90, 270), *lid(x0 + w, 1.6, 0.25 * r, r, -90, 90)], closed=True, color=EDGE, width=1.0,
           fill=tint(WATER, 0.5))
    c.path(lid(x0 + w, 1.6, 0.25 * r, r), closed=True, color=EDGE, width=1.0, fill=tint(WATER, 0.8))
    d, h, _ = tube(0.1)
    upright(c, 10.2, 1.4, s * d, s * h)
    for x, y, words, value in ((1.5, 4.1, "ball", 1.0), (5.1, 4.1, "cylinder", SIZES["can"]), (8.5, 4.1, "half ball", SIZES["half"]),
                               (12.0, 4.1, "cube", SIZES["cube"]), (3.9, 0.55, "rod", SIZES["rod"]),
                               (10.2, 0.55, "disc", SIZES["disc"])):
        c.text((x, y), STRUT + f"{words} {value:.2f}" if value > 1 else STRUT + "ball 1")
    c.segment((0.3, 3.4), (13.1, 3.4), color=GREY, width=0.3)
