"""F2, Chapter 8, fig:dis-lab-which-layer. The closed bottle of the home lab in four states."""

from _f2_08 import DYE, STEEL, WATER, note, tint
from _f2_08_funnel import OIL

from chb.figlib import FULL, figure
from chb.figlib import chem as ch  # noqa: F401

COLOURS = "real"
W, H, S = 1.7, 6.4, 7.6          # half width of the bottle, height of its wall, height of its shoulder


def wall(up=True):
    pts = [(-W, 0.2), (-W + 0.2, 0), (W - 0.2, 0), (W, 0.2), (W, H), (0.62, S), (0.62, S + 0.5), (-0.62, S + 0.5), (-0.62, S), (-W, H)]
    return pts if up else [(x, S + 1.1 - y) for x, y in pts]


def bottle(c, up=True):
    c.path(wall(up), closed=True, color="ink", fill=None, width=1.3)
    y = (S + 0.45, S + 1.1) if up else (0, 0.65)
    c.path([(-0.78, y[0]), (0.78, y[0]), (0.78, y[1]), (-0.78, y[1])], closed=True, color="ink", fill=tint(STEEL, 0.3))


def layer(c, a, b, fill):
    c.path([(-W, a), (W, a), (W, b), (-W, b)], closed=True, color=None, fill=fill)


@figure("f2-08-lab-which-layer", size=(FULL, 2.5), panels=4, share=False, kind="apparatus",
        alt="Four bottles with a screw cap. In the first a layer of oil stands on a layer of water, and a drop falls through the oil. The second is upside down, and the liquids are mixed in drops. "
            "The third stands again, and it is cloudy from below to above. In the fourth the lower layer is blue, the upper one has the colour of oil, and the border is a line.")
def lab(*cs):
    names = ("one drop falls in", "ten slow turns", "the clock starts", "the clock stops")
    blue, both = tint(DYE, 0.45), "#e4dfc6"
    dots = [(-1.2, 0.5), (-0.4, 0.9), (0.7, 0.45), (1.25, 1.1), (0.2, 1.6), (-1.0, 1.7), (0.95, 2.0), (-0.3, 2.4), (1.3, 2.7), (-1.25, 2.7), (0.45, 2.95), (-0.75, 3.05)]
    for k, (c, name) in enumerate(zip(cs, names, strict=True)):
        c.view(-3.6, 3.6, -0.5, 9.5)
        c.caption = name
        if k in (0, 3):
            layer(c, 0.1, 1.75, tint(WATER, 0.82) if k == 0 else blue)
            layer(c, 1.75, 3.5, OIL)
            c.segment((-W, 1.75), (W, 1.75), color="ink", width=0.9)
            c.segment((-W, 3.5), (W, 3.5), color="muted", width=0.8)
        elif k == 2:
            layer(c, 0.1, 3.5, both)
            c.segment((-W, 3.5), (W, 3.5), color="muted", width=0.8)
            for x, y in dots:
                c.circle((x, y), 0.16, fill=OIL, color="muted", width=0.5)
        else:
            top = S + 1.1
            c.path([(-0.62, 0.65), (0.62, 0.65), (0.62, top - S), (W, top - H), (W, 4.75), (-W, 4.75), (-W, top - H), (-0.62, top - S)], closed=True, color=None, fill=both)
            c.segment((-W, 4.75), (W, 4.75), color="muted", width=0.8)
            for x, y in dots:
                c.circle((0.9 * x, y + 1.6), 0.16, fill=OIL, color="muted", width=0.5)
        bottle(c, up=k != 1)
        if k == 0:
            c.circle((0.0, 2.7), 0.24, fill=tint(WATER, 0.35), color=WATER)
            c.arrow((0.75, 3.2), (0.75, 2.2), color="ink")
        if k == 1:
            c.arrow((2.5, 6.6), (2.5, 3.0), color="ink")
    note(cs[0], (-1.45, 0.75), "water", (-1.45, 0.75), pos="right")
    note(cs[0], (-1.45, 5.0), "oil", (-1.0, 3.2), pos="right")
    note(cs[3], (-1.45, 0.75), "water", (-1.45, 0.75), pos="right")
    note(cs[3], (-1.45, 2.6), "oil", (-1.45, 2.6), pos="right")
