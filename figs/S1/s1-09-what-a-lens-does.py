"""S1, Chapter 9, fig:grn-what-a-lens-does. A hand lens over a picture book. No window and no Sun are in the picture."""

import numpy as np
from _s1 import CM, INK, TABLE, Art, dense, ground, hand, lens, oval, page, person, tube

from chb.figlib import FULL, figure

COLOURS = "real"


def flower(a):
    a.stroke([(0, -1.0), (0.05, -0.4), (0, 0)], "#3E9B5B", 3.2 * a.size ** 0.5)
    a.shape(oval((0.24, -0.62), 0.26, 0.11, 35), "#3E9B5B", INK, 0.8)
    for t in np.linspace(0, 360, 6, endpoint=False):
        a.shape(oval((0.32 * np.cos(np.radians(t)), 0.32 * np.sin(np.radians(t))), 0.24, 0.17, t), "#E4483C", INK, 0.8)
    a.dot((0, 0), 0.18, "#F8D24A", INK, 0.8)


@figure("s1-09-what-a-lens-does", size=(FULL, 2.9), kind="drawing",
        alt="Mai holds a hand lens over an open picture book on a table. On the page stand three small flowers. The flower in the lens looks big. The "
            "grandfather stands beside her.")
def what_a_lens_does(c):
    page(c, FULL, 2.9)
    b = (0.05, 0.05, 13.4, CM * 2.9 - 0.05)
    ground(c, *b)
    g = person(c, "grandfather", (11.6, 1.6), 0.6, left=(-1.5, 2.6), right=(1.2, 2.4), look=(-1, -0.7))
    m = person(c, "mai", (2.0, 1.65), 0.66, left=(-1.1, 2.2), right=(0.9, 1.3), look=(1, -0.6))
    ground(c, *b, floor=3.3, wall=None, under=TABLE)
    a = Art(c)
    for s in (-1, 1):
        a.shape(dense([(6.7, 0.65), (6.7 + 3.35 * s, 0.45), (6.7 + 2.9 * s, 3.55), (6.7, 3.75)], 0.3), "#FFFFFF", "#5B6472", 1.3)
    for k in range(5):
        a.stroke([(3.95 + 0.06 * k, 1.05 + 0.45 * k), (6.2, 1.18 + 0.45 * k)], "#A9BBD6", 1.6, soft=False)
    for x, y in ((7.2, 1.2), (9.3, 1.2)):
        flower(Art(c, (x, y), 0.45))
    q = (8.25, 2.5)
    a.shape(oval(q, 1.0, 1.0, n=80), "#FFFFFF", None)
    flower(Art(c, (q[0], q[1] + 0.22), 0.95))
    lens(c, q, 1.0, handle=152)
    e = np.array(q) + 2.0 * np.array((np.cos(np.radians(152)), np.sin(np.radians(152)))) * 1.0
    s = m.T((0.72, 3.62))[0]
    a.shape(tube([s, (s + e) / 2 + (0, -0.25), e], 0.36, 0.28), "#F4CFA6")
    a.shape(tube([s, s + 0.55 * ((s + e) / 2 + (0, -0.25) - s) * 2 * 0.7], 0.42, 0.38), "#E4483C")
    a.dot(e, 0.2, "#F4CFA6", INK, 1.1)
