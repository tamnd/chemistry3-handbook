"""F1, Chapter 8, fig:vec-turn-and-mirror. A mitten, a turned mitten and a mirrored mitten, with the sign of the triple product."""

import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM

from chb.figlib import FULL, figure, tint


def outline():
    """The mitten with the palm to the reader: the hand up, the thumb to the right."""
    hand = [(-0.55, -0.75), (-0.6, 0.35)]
    hand += [(0.6 * math.cos(t), 0.55 + 0.75 * math.sin(t)) for t in np.linspace(math.pi, 0, 24)]
    hand += [(0.6, 0.15)]
    hand += [(1.08 + 0.21 * math.cos(t), 0.33 + 0.21 * math.sin(t)) for t in np.linspace(2.3, -0.9, 14)]
    hand += [(0.62, -0.42), (0.55, -0.75)]
    return np.array(hand)


@figure("f1-08-turn-and-mirror", size=(FULL, 2.2), panels=3, kind="drawing",
        alt="Three mittens with the palm toward the reader. The first one has its thumb on the right. The second one is the first one "
            "turned on the page by 70 degrees. The third one is the mirror image, with the thumb on the left. The signs are plus, plus and minus.")
def turn_and_mirror(*panels):
    t = math.radians(70)
    moves = [np.eye(2), np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]), np.array([[-1.0, 0], [0, 1.0]])]
    for c, move, words in zip(panels, moves, ("a mitten", "turned", "in the mirror"), strict=True):
        c.fixed = 1.0
        thumb, tip = move @ np.array([1.0, 0.27]), move @ np.array([0.0, 1.1])
        sign = np.dot(np.append(thumb, 0), np.cross(np.append(tip, 0), [0, 0, 1]))
        assert (sign > 0) == (np.linalg.det(move) > 0)
        c.polygon([tuple(move @ p) for p in outline()], fill=tint("#B8860B", 0.72), color="ink", width=1.1)
        cuff = np.array([(-0.68, -1.1), (0.68, -1.1), (0.68, -0.75), (-0.68, -0.75)])
        c.polygon([tuple(move @ p) for p in cuff], fill=tint("#B8860B", 0.4), color="ink", width=1.1)
        c.arrow((0, 0), tuple(tip), color=SECOND, width=1.9)
        c.arrow((0, 0), tuple(thumb), color=FIRST, width=1.9)
        c.circle((0, 0), 0.13, fill="white", color=SUM, width=1.4)
        c.point((0, 0), r=2.0, color=SUM)
        c.view(-1.75, 1.75, -1.35, 1.55)
        c.caption = f"{words}: {'plus' if sign > 0 else 'minus'}"
