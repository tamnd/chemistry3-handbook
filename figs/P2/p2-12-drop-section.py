"""P2, Chapter 12, fig:cor-drop-section. The drop as a cell: what moves where, in the iron and in the water."""

from _p2_12 import ELECTRON, IRON, WATER, A, crumbs, electron, plate

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el

W, H = 5.6, 2.6                                                              # half the width and the height of the drawing


def top(x):
    return H * (1 - (x / W) ** 2) ** 0.7


@figure("p2-12-drop-section", size=(FULL, 2.95), kind="mechanism",
        alt="A section through a drop on iron, with the height drawn too large. In the middle iron goes into the water as "
            "ions with two plus and leaves a pit. Electrons run through the iron from the middle to both rims. At the "
            "rims oxygen comes in from the air, takes the electrons with water, and makes hydroxide. Iron ions go outward "
            "and hydroxide goes inward, and rust falls where they meet.")
def section(c):
    assert A == 4.0
    c.path([(-W + 2 * W * i / 80, top(-W + 2 * W * i / 80)) for i in range(81)], closed=True, color=None,
           fill=tint(WATER, 0.72), layer=BACK)
    c.path([(-W + 2 * W * i / 80, top(-W + 2 * W * i / 80)) for i in range(81)], color=WATER, width=1.3)
    plate(c, -7.2, -1.7, 7.2, 0, IRON, 0.6, width=0)
    c.segment((-7.2, 0), (-1.2, 0), width=0.9)
    c.segment((1.2, 0), (7.2, 0), width=0.9)
    pit = [(-1.2 + 2.4 * i / 30, -0.42 * (1 - (2 * i / 30 - 1) ** 2)) for i in range(31)]
    c.path(pit, closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
    c.path(pit, closed=True, color=None, fill=tint(WATER, 0.72))
    c.path(pit, width=0.9)
    for s in (-1, 1):
        el.atom(c, (0.5 * s, 0.4), "Fe", r=0.36, charge=2)
        c.arrow((0.98 * s, 0.75), (1.85 * s, 1.0), color="muted", width=1.0)
        crumbs(c, 1.95 * s - 0.6, 1.95 * s + 0.6, 0, 0.55, n=75, seed=4 + s)
        c.label((3.45 * s, 0.42), "\\mathrm{OH^-}", pos="center", size="footnotesize")
        c.arrow((3.05 * s, 0.62), (2.5 * s, 0.9), color="muted", width=1.0)
        for d in (-0.2, 0.2):
            el.atom(c, (5.0 * s + d, 2.25), "O", r=0.23)
        c.arrow((4.9 * s, 1.9), (4.55 * s, 0.16), color="muted", width=1.0)
        c.arrow((1.0 * s, -0.95), (4.5 * s, -0.95), color=ELECTRON, width=1.1)
        for d in (1.9, 2.9):
            electron(c, (d * s, -0.95), 0.16)
        c.text((5.55 * s, -0.4), "takes", color="ink")
        c.text((2.15 * s, 1.35), "rust")
    c.text((0, -0.72), "gives", color="ink")
    c.text((0, 1.85), "salt water")
    c.text((0, -1.42), "iron: the wire")
    c.text((-6.55, 1.15), "air")
