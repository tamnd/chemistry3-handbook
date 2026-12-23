"""S14, Chapter 8, fig:met-all-start-together. A full hose and a full wire: everything in them starts at the same time."""

from _s14_08 import FILL, MARK, NOTE, POOL, STEEL, STRUT, electron, page, ring, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WATER, EARTH = "#8EC5E8", "#2F6B8F"


@figure("s14-08-all-start-together", size=(FULL, 2.4), kind="drawing",
        alt="Above a hose full of water between a tap and an open end; all parts of the water have equal arrows to the right, and water comes out at the end. Below a wire between a switch "
            "and a lamp; all electrons in it have equal arrows to the right.")
def all_start_together(c):
    page(c, FULL, 2.4)
    y = 4.55
    c.polygon([(2.2, y - 0.3), (11.4, y - 0.3), (11.4, y + 0.3), (2.2, y + 0.3)], fill=tint(WATER, 0.35), color=None, layer=FILL)
    for s in (-1, 1):
        c.segment((2.2, y + 0.3 * s), (11.4, y + 0.3 * s), color=EARTH, width=2.4)
    c.polygon([(1.45, y - 0.22), (2.2, y - 0.4), (2.2, y + 0.4), (1.45, y + 0.22)], fill=STEEL, color="ink", width=0.8)
    c.segment((1.75, y + 0.3), (1.75, y + 0.72), color="ink", width=2.0)
    c.segment((1.4, y + 0.75), (2.1, y + 0.75), color="ink", width=3.0)
    for k in range(6):
        x = 2.75 + 1.48 * k
        c.circle((x, y), 0.17, fill=NOTE if k == 0 else EARTH, color="white", width=0.5)
        c.arrow((x + 0.25, y), (x + 0.95, y), color="ink", width=1.3)
    c.path([(11.4, y + 0.1), (12.1, y - 0.02), (12.6, y - 0.4), (12.85, y - 0.95)], color=EARTH, width=3.2, smooth=True)
    c.text((1.75, y + 1.15), STRUT + "tap")
    c.text((12.3, y + 0.65), STRUT + "water, at once")
    c.text((6.6, y + 0.85), STRUT + "full hose")
    y = 1.65
    c.polygon([(3.0, y - 0.3), (11.5, y - 0.3), (11.5, y + 0.3), (3.0, y + 0.3)], fill=POOL, color="muted", width=0.8, layer=FILL)
    ph.switch(c, (0.9, y), (3.0, y), closed=True)
    ph.lamp(c, (11.5, y), (13.2, y), r=0.3, color=MARK)
    for k in range(6):
        x = 3.4 + 1.4 * k
        electron(c, x, y, 0.15)
        if k == 0:
            ring(c, (x, y), 0.22, NOTE, 2.0)
        c.arrow((x + 0.28, y), (x + 0.9, y), color="ink", width=1.3)
    c.text((1.95, y + 0.85), STRUT + "switch")
    c.text((12.35, y + 0.85), STRUT + "light, at once")
    c.text((7.2, y + 0.85), STRUT + "wire, full of electrons")
    c.circle((3.0, 0.45), 0.13, fill=NOTE, color=None)
    c.text((3.3, 0.45), STRUT + "this one is not the one that comes out", pos="right", gap=0)
