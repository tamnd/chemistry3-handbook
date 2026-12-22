"""F2, Chapter 4, fig:wei-last-drop. The tip of a pipette in the air, on the wall, and what stays in it at the end."""

import math

from _f2_04 import PUSH, STEEL, WATER, tint

from chb.figlib import FULL, figure


def tip(c, x, y, water, lean=0.0):
    a = math.radians(lean)

    def put(u, v):
        return (x + u * math.cos(a) + v * math.sin(a), y - u * math.sin(a) + v * math.cos(a))

    def r(v):
        return 0.45 + 1.25 * min(1.0, v / 7)
    zs = [water * i / 12 for i in range(13)]
    c.path([put(-r(z), z) for z in zs] + [put(r(z), z) for z in reversed(zs)], closed=True, fill=tint(WATER, 0.6), color=None)
    c.segment(put(-r(water), water), put(r(water), water), color=WATER, width=1.0)
    for s in (-1, 1):
        c.path([put(s * r(z), z) for z in (0, 7, 11)], width=1.2)
    return put


@figure("f2-04-last-drop", size=(FULL, 2.25), panels=3, kind="apparatus",
        alt="The tip of a pipette, enlarged, three times. A: in the air a drop hangs from the tip. B: the tip touches the wet wall of a flask, and the water "
            "runs down the wall. C: at the end a little water stays in the tip, and nobody blows it out.")
def last_drop(a, b, d):
    for c in (a, b, d):
        c.view(-7, 7, -5.4, 11)
    tip(a, 0, 0, 9)
    drop = [(1.2 * math.cos(math.radians(t)), -1.65 + 1.2 * math.sin(math.radians(t))) for t in range(145, 396, 10)]
    a.path([(-0.45, 0), *drop, (0.45, 0)], closed=True, fill=tint(WATER, 0.6), color=WATER, width=0.8)
    a.path([(3.7, -1.4), (1.5, -1.4)], color=PUSH, width=1.0, arrow="->")
    a.text((3.8, -1.4), "hangs", pos="right", color=PUSH, gap=2)
    a.caption = "in the air: a drop too little"
    for c, water in ((b, 6), (d, 1.6)):
        w = 0.45
        c.path([(-3.1, 11), (-1.5, -5.4)], width=2.0, color=STEEL)
        put = tip(c, -1.42 + w, 0, water, 0)
        edge = [(-2.57 + 0.0976 * (5.5 - v) + 0.16, v) for v in (0.6, 0, -2, -4, -5.4)]
        c.path(edge, color=WATER, width=2.6 if water > 3 else 1.6)
        assert put
    b.path([(-0.4, -1.2), (-0.1, -4.6)], color=WATER, width=1.0, arrow="->")
    b.text((0.4, -3), "runs down", pos="right", color=WATER, gap=2)
    b.caption = "on the wet wall: it runs off"
    d.path([(3.2, 0.9), (0.2, 0.9)], color=PUSH, width=1.0, arrow="->")
    d.text((3.3, 0.9), "stays", pos="right", color=PUSH, gap=2)
    d.caption = "the rest stays in the tip"
