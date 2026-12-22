"""F3, Chapter 13, fig:con-lab-three-times. Why one percent in the width gives three in the volume: three slabs on a cube."""

from _f3_13 import FIXED, OTHER, READ, tint

from chb.figlib import FULL, figure


@figure("f3-13-lab-three-times", size=(FULL, 2.2), kind="drawing",
        alt="On the left a cube. On the right the same cube with three thin plates that stand a little away from it: one on the right side, one on top and one behind. "
            "Each plate is one percent of the cube, so the volume grows by three percent.")
def lab_three_times(c):
    def box(x, y, w, h, dx, dy, colour):
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(colour, 0.55), color=colour, width=0.8)
        c.polygon([(x, y + h), (x + w, y + h), (x + w + dx, y + h + dy), (x + dx, y + h + dy)], fill=tint(colour, 0.75), color=colour, width=0.8)
        c.polygon([(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)], fill=tint(colour, 0.35), color=colour, width=0.8)

    s, dx, dy, t = 2.6, 1.0, 0.6, 0.14
    box(0.4, 0.6, s, s, dx, dy, READ)
    c.text((0.4 + s / 2, 0.15), "100 parts", pos="center")
    c.arrow((4.6, 2.2), (6.0, 2.2), width=1.0)
    c.text((5.3, 2.6), "each edge", pos="center")
    c.text((5.3, 1.8), "1 percent longer", pos="center")
    x, y, gap = 7.3, 0.6, 0.45
    box(x + dx + 0.42, y + dy + 0.25, s, s, 0.09, 0.055, FIXED)
    box(x, y, s, s, dx, dy, READ)
    box(x + s + gap, y, t, s, dx, dy, OTHER)
    box(x, y + s + gap, s, t, dx, dy, OTHER)
    c.text((x + s / 2, 0.15), "100 parts and three plates", pos="center")
    c.view(0, 13.3, -0.1, 4.9)
