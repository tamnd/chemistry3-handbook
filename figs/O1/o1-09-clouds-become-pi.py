"""O1, Chapter 9, fig:eli-clouds. The clouds of the C-H and the C-Br bond in one plane, the pi cloud, and the C-H bond turned by 90 degrees."""

import numpy as np
from _o1_09 import CENTRE, GO, OUT, WRONG, arrow, ball, cross, page, tint, words

from chb.figlib import FULL, figure

GREY = "#6B7280"


def lobe(c, p, d, length, wide, colour, dash="solid", fill=True):
    """A cloud that starts at p and points along d."""
    d = np.asarray(d, float) / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    t = np.linspace(0, 2 * np.pi, 80)
    pts = [np.asarray(p, float) + length * (1 - np.cos(a)) / 2 * d + wide * np.sin(a) * abs(np.sin(a / 2)) ** 1.5 * n for a in t]
    c.path(pts, closed=True, fill=tint(colour, 0.72) if fill else None, color=colour, width=0.9, dash=dash)


@figure("o1-09-clouds-become-pi", size=(FULL, 2.5), kind="orbital",
        alt="Three pictures of two carbon atoms. Left: the cloud of the C-H bond stands up on the left atom, and beside it on the right atom stands the empty back side of the "
            "C-Br bond, whose cloud points down. Middle: one pi cloud above and one below both atoms. Right: the C-H cloud is turned to the reader, and beside the back side is no cloud.")
def clouds(c):
    page(c, FULL, 2.5)
    y, w = 3.35, 1.25
    for k, x in enumerate((0.95, 5.95, 10.65)):
        a, b = np.array([x, y]), np.array([x + w, y])
        up, down = np.array([-0.12, 1.0]), np.array([0.12, -1.0])
        if k != 1:
            lobe(c, b, up, 1.35, 0.42, OUT, "dashed", False)
            lobe(c, b, down, 1.75, 0.45, OUT)
        if k == 0:
            lobe(c, a, up, 1.75, 0.45, GO)
        if k == 1:
            for s in (1, -1):
                t = np.linspace(0, 2 * np.pi, 100)
                c.path([(x + w / 2 + 1.12 * np.sign(np.cos(u)) * abs(np.cos(u)) ** 0.8, y + s * (0.78 + 0.6 * np.sin(u))) for u in t], closed=True, fill=tint(CENTRE, 0.72), color=CENTRE, width=0.9)
            for s in (0.06, -0.06):
                c.segment(a + [0, s], b + [0, s], color="ink", width=1.3)
        else:
            c.segment(a, b, color="ink", width=1.5)
        for q in ([(-0.75, -0.42), (-0.6, -0.8)] if k == 0 else [(-0.75, 0.16), (-0.75, -0.16)] if k == 1 else [(-0.72, 0.5), (-0.72, -0.5)]):
            c.segment(a, a + np.array(q), color=GREY, width=1.2)
        for q in ([(0.75, 0.42), (0.6, 0.8)] if k != 1 else [(0.75, 0.16), (0.75, -0.16)]):
            c.segment(b, b + np.array(q), color=GREY, width=1.2)
        ball(c, a, 0.2, CENTRE)
        ball(c, b, 0.2, CENTRE)
        if k == 0:
            ball(c, a + 1.42 * up, 0.21, GO, r"$\mathrm{H}$")
        if k != 1:
            ball(c, b + 1.62 * down, 0.3, OUT, r"$\mathrm{Br}$")
        if k == 2:                                          # the bond to H comes out of the page
            t = np.linspace(0, 2 * np.pi, 60)
            c.path([(a[0] - 0.05 + 0.42 * np.cos(u), a[1] - 0.05 + 0.42 * np.sin(u)) for u in t], closed=True, fill=tint(GO, 0.72), color=GO, width=0.9)
            ball(c, a + [-0.05, -0.05], 0.21, GO, r"$\mathrm{H}$")
    arrow(c, (3.35, y), (4.6, y))
    words(c, 1.6, 0.45, "in one plane")
    words(c, 6.55, 0.45, r"one $\pi$ cloud", CENTRE)
    words(c, 11.2, 0.45, "turned by 90°", WRONG)
    cross(c, 13.0, 1.9, 0.2)
