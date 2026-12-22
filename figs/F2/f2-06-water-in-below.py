"""F2, Chapter 6, fig:bat-water-in-below. The jacket of a condenser with the water going in at the lower arm, and at the upper arm."""

from _f2_06 import HOT, WATER_IN, condenser, cross, good, hung

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-water-in-below", size=(FULL * 0.9, 3.5), panels=2, kind="drawing",
        alt="Two condensers. On the left the water goes in at the lower arm and out at the upper one, and the jacket is full. On the right it goes in at the upper arm and runs out below: the "
            "jacket is only partly full, behind most of the inner tube there is air, and the vapour climbs higher.")
def below(a, b):
    for c, cap, full, height in ((a, "in below, out above", 1.0, 0.27), (b, "in above, out below", 0.22, 0.75)):
        c.view(-9, 9, 2.6, 27.8)
        c.caption = cap
        p = hung(c, (0, 0), 250, 100, neck=3.0, vapour=HOT)
        k = condenser(c, (0, float(p.port("mouth")[1])), length=13.0, height=height, side=1, full=full)
        low, high = k["in"], k["out"]
        up, down = (low, high) if c is a else (high, low)
        c.path([(up[0] + 3.0, up[1]), (up[0] + 0.2, up[1])], arrow="->", width=1.8, color=WATER_IN)
        c.path([(down[0] + 0.2, down[1]), (down[0] + 3.0, down[1])], arrow="->", width=1.8, color=WATER_IN)
        if c is b:
            c.path([(1.1, k["high"] - 1.0), (1.05, k["low"] + 3.2)], width=2.2, color=WATER_IN)
            c.text((-3.2, k["low"] + 7.0), "air here", pos="left", gap=0, size="small", color=HOT)
            c.segment((-3.0, k["low"] + 7.0), (-1.0, k["low"] + 7.0), width=0.8, color=HOT)
        else:
            c.text((-3.2, k["low"] + 8.4), "water", pos="left", gap=0, size="small")
            c.segment((-3.0, k["low"] + 8.4), (-1.0, k["low"] + 8.4), width=0.8)
        c.segment((-1.7, k["ring"]), (-3.0, k["ring"] + (0.9 if c is b else 0)), width=1.2, color=HOT)
        c.text((-3.2, k["ring"] + (0.9 if c is b else 0)), "ring", pos="left", gap=0, size="small", color=HOT)
    good(a, (-7.2, 26.0), 1.0)
    cross(b, (-7.2, 26.0), 1.0)
