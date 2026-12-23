"""O1, Chapter 8, fig:sub-full-cloud. The full cloud of the nucleophile and the empty cloud of the bond between carbon and bromine.
The shapes are drawn by hand."""

import numpy as np
from _o1 import cross
from _o1_08 import CENTRE, IN, OUT, WRONG, arrow, ball, page, tint, words

from chb.figlib import FULL, figure


def lobe(c, x, y, angle, length, broad, fill, dash="solid"):
    """A lobe that starts at (x, y) and points along the angle in degrees."""
    t = np.linspace(0, np.pi, 60)
    u = length * np.sin(t / 2) ** 2 * 1.0
    v = broad * np.sin(t) * np.sin(t / 2) ** 0.8
    a = np.radians(angle)
    pts = np.concatenate([np.stack([u, v], 1), np.stack([u, -v], 1)[::-1]])
    pts = pts @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) + [x, y]
    c.path(pts, closed=True, fill=fill, color="ink", width=0.8, dash=dash)


@figure("o1-08-full-cloud-behind", size=(FULL, 2.35), kind="orbital",
        alt="On the left an oxygen atom with a full lobe that points to the right. In the middle a carbon atom, on the right a bromine atom. The empty "
            "cloud of their bond has a large lobe to the left of carbon, two small ones between the atoms and one to the right of bromine. The full lobe "
            "points at the large empty one. An arrow from the right to the front of carbon is crossed out: the bromine atom is in the way.")
def full_cloud(c):
    page(c, FULL, 2.35)
    y, o, k, b = 3.2, 1.7, 7.3, 9.6
    empty = tint(OUT, 0.72)
    lobe(c, o, y, 0, 2.2, 0.72, tint(IN, 0.45))
    lobe(c, k, y, 180, 2.6, 1.0, empty, "dashed")
    lobe(c, k, y, 0, 0.95, 0.42, "white", "dashed")
    lobe(c, b, y, 180, 1.15, 0.48, empty, "dashed")
    lobe(c, b, y, 0, 1.7, 0.75, "white", "dashed")
    ball(c, (o, y), 0.3, IN, r"$\mathrm{O}$")
    ball(c, (k, y), 0.3, CENTRE, r"$\mathrm{C}$")
    ball(c, (b, y), 0.36, OUT, r"$\mathrm{Br}$")
    arrow(c, (o + 2.35, y), (k - 2.72, y), "ink", 1.3)
    words(c, o + 1.0, y - 1.6, "full: a pair is in it")
    words(c, k - 0.4, y - 1.6, "empty, and large behind")
    arrow(c, (9.35, 5.35), (7.7, 3.7), WRONG, 1.3)
    cross(c, 8.6, 4.6)
    words(c, 9.55, 5.4, "in front: in the way", WRONG, "right")
    words(c, 6.7, 0.5, "shapes drawn by hand", "mutedtext")
