"""F4, Chapter 12, fig:smi-look. The eye at the first neighbour, and the other three in a circle, for the two turn signs."""

import numpy as np
from _f4_12 import COUNT, MARK, PLUS, line, page, tint

from chb.figlib import FULL, figure


def dial(c, p, sign, r=1.15):
    """What the eye sees: the centre, three arms, and an arrow that goes round in the order 2, 3, 4."""
    s = 1 if sign == "@" else -1
    c.circle(p, r + 0.62, n=90, fill=tint(PLUS, 0.94), color="light", width=0.8)
    place = []
    for k in range(3):
        a = np.radians(90 + s * 120 * k)
        q = np.array([p[0] + r * np.cos(a), p[1] + r * np.sin(a)])
        c.segment(p, q, color="#64748B", width=1.6)
        place.append(q)
    for k, q in enumerate(place):
        c.circle(q, 0.27, n=40, fill="white", color=MARK, width=1.1)
        c.text(q, str(k + 2), color=MARK)
    for k in range(2):
        a = np.radians(np.linspace(90 + s * (120 * k + 24), 90 + s * (120 * k + 96), 24))
        c.path([(p[0] + 0.78 * r * np.cos(t), p[1] + 0.78 * r * np.sin(t)) for t in a], color=COUNT, width=1.7)
        e, d = a[-1], s * np.array([-np.sin(a[-1]), np.cos(a[-1])])
        q = np.array([p[0] + 0.78 * r * np.cos(e), p[1] + 0.78 * r * np.sin(e)])
        c.arrow(q - 0.02 * d, q + 0.16 * d, color=COUNT, width=1.7)
    c.circle(p, 0.3, n=40, fill="white", color="ink", width=1.1)
    c.text(p, "1", color="ink")


@figure("f4-12-look-from-the-first", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left a centre with four neighbours. An eye stands behind neighbour 1 and looks at the centre, and the neighbours 2, 3 and 4 point away from it. "
            "In the middle what the eye sees for one at sign: 1 is in front of the centre, and an arrow leads from 2 to 3 to 4 against the clock. Right the "
            "same for two at signs: the arrow goes with the clock.")
def look_from_the_first(c):
    page(c, FULL, 2.2)
    centre = np.array([2.75, 3.3])
    for q, n, w in (((1.35, 3.3), "1", 1.6), ((3.4, 4.5), "2", 1.6), ((4.05, 2.95), "4", 1.6), ((3.2, 2.1), "3", 1.6)):
        c.segment(centre, q, color="#64748B", width=w)
        c.circle(q, 0.27, n=40, fill="white", color=MARK if n != "1" else "ink", width=1.1)
        c.text(q, n, color=MARK if n != "1" else "ink")
    c.circle(centre, 0.27, n=40, fill=tint("ink", 0.86), color="ink", width=1.1)
    c.text(centre, "C")
    t = np.linspace(-1, 1, 30)
    eye = np.array([0.42, 3.3])
    c.path([(eye[0] + 0.33 * u, eye[1] + 0.17 * (1 - u * u)) for u in t], color=PLUS, width=1.3)
    c.path([(eye[0] + 0.33 * u, eye[1] - 0.17 * (1 - u * u)) for u in t], color=PLUS, width=1.3)
    c.circle(eye, 0.1, n=30, fill=PLUS, color=None)
    c.text((2.3, 0.45), r"\strut look from the first", color="mutedtext")
    for x, sign, words in ((7.1, "@", "against the clock"), (11.4, "@@", "with the clock")):
        dial(c, (x, 3.3), sign)
        line(c, x, 1.05, sign, pitch=0.36, size="Large", centre=True, plain=True)
        c.text((x, 0.45), rf"\strut {words}", color="mutedtext")
    c.segment((4.85, 0.4), (4.85, 5.3), color="light", width=0.8)
