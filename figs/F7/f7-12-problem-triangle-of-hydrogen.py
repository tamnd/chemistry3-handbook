"""F7, Chapter 12, fig:brk-problem-triangle. Three hydrogen atoms and their levels with two and with three electrons."""

import numpy as np
from _f7_12 import DARK, MIRROR, TURN, page, polar, shelf

from chb.figlib import WIDE, figure


@figure("f7-12-problem-triangle-of-hydrogen", size=(WIDE, 2.2), kind="drawing",
        alt="Left, three hydrogen atoms with the numbers 1, 2 and 3 at the corners of a triangle with equal sides. Right, two level drawings with a low single level and a high pair. With two electrons the low level is full and the pair is empty. With three electrons one more stands in the pair.")
def triangle(c):
    page(c, WIDE, 2.2)
    h = np.linalg.eigvalsh(-(np.ones((3, 3)) - np.eye(3)))
    assert np.allclose(h, (-2, 1, 1))
    pts = [polar(1.35, a, (2.2, 2.6)) for a in (90, 210, 330)]
    c.path(pts, closed=True, color="#94A3B8", width=2.0)
    for k, p in enumerate(pts):
        c.circle(p, 0.36, fill="#E2E8F0", color=DARK, width=1.0)
        c.text(p, str(k + 1), size="small")
    for x, n, name in ((5.0, 2, r"\mathrm{H_3^+}"), (8.0, 3, r"\mathrm{H_3}")):
        shelf(c, x + 0.4, 1.75, 0.9, electrons=2, color=TURN)
        shelf(c, x, 4.2, 1.7, electrons=n - 2, many=2, color=MIRROR)
        c.label((x + 0.85, 0.65), name, pos="center")
