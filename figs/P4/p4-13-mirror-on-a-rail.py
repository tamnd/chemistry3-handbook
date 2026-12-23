"""P4, Chapter 13, fig:jum-mirror-on-a-rail. One flash, two ways."""

from _p4_13 import FULL, HIDDEN, LIGHT, PUSH, page, tint, way, cell

from chb.figlib import figure


@figure("p4-13-mirror-on-a-rail", size=(FULL, 3.0), kind="apparatus",
        alt="A flash comes from the left to a glass plate that divides it. One part, the pump, goes straight to the cell. The other part, the probe, goes down to a pair of mirrors on a rail and back, and then to the same "
            "cell. An arrow with two tips along the rail has the letter d.")
def rail(c):
    page(c, FULL, 3.0)
    y = 5.7
    c.text((0.1, y + 0.45), "one short flash", pos="right", gap=0)
    c.path([(0.2, y), (2.9, y)], color=LIGHT, width=3.0, arrow="->")
    c.segment((2.6, y + 0.45), (3.5, y - 0.45), width=2.0)
    c.text((3.4, y + 0.75), "divider", pos="center")
    c.path([(3.05, y), (11.0, y)], color=PUSH, width=2.2, arrow="->")
    c.text((7.0, y + 0.4), "pump: it starts the reaction", pos="center", color=PUSH)
    # the probe
    ym1, ym2, xm = 2.9, 1.7, 7.4
    c.path([(3.05, y), (3.05, ym1), (xm, ym1)], color=LIGHT, width=2.0)
    c.path([(xm, ym1), (xm, ym2), (3.9, ym2)], color=LIGHT, width=2.0)
    c.path([(3.9, ym2), (3.9, 3.9), (10.3, 3.9), (11.05, y - 0.35)], color=LIGHT, width=2.0, arrow="->")
    for p, q in (((2.7, ym1 + 0.35), (3.4, ym1 - 0.35)), ((3.55, ym2 + 0.35), (4.25, ym2 - 0.35)), ((3.55, 3.55), (4.25, 4.25)), ((9.95, 3.75), (10.65, 4.02))):
        c.segment(p, q, width=2.4)
    c.segment((xm - 0.3, ym1 + 0.3), (xm + 0.3, ym1 - 0.3), width=2.6)
    c.segment((xm + 0.3, ym2 + 0.3), (xm - 0.3, ym2 - 0.3), width=2.6)
    c.text((7.0, 4.25), "probe: it looks, a little later", pos="center", color="ink")
    c.segment((4.9, 1.0), (12.4, 1.0), width=1.0)
    for i in range(16):
        c.segment((4.9 + 0.5 * i, 1.0), (4.9 + 0.5 * i, 0.85), width=0.8)
    c.path([(xm + 0.5, 2.3), (xm + 2.6, 2.3)], color=HIDDEN, width=1.8, arrow="<->")
    c.label((xm + 1.55, 2.65), "d", pos="center", color=HIDDEN)
    c.text((xm + 0.5, 1.75), "the way grows by $2d$", pos="right", gap=0, color=HIDDEN)
    c.text((8.6, 0.45), "rail", pos="center")
    cell(c, 11.55, y - 0.9, 0.9, 1.7, HIDDEN, 0.7)
    c.text((11.55, y + 1.1), "cell", pos="center")
    way(c, (12.1, y - 0.1), (12.7, y - 0.35), color=LIGHT, width=1.8)
    c.text((12.65, y - 0.85), "detector", pos="center")
