"""F1, Chapter 9, fig:eig-arrows-that-stay. A fan of arrows and their images under the glucose matrix; two directions stay."""

import math

import numpy as np

from _f1_09 import KEEP, OTHER, REST, M

from chb.figlib import FULL, figure

DEG = math.degrees(math.atan2(REST[1], REST[0]))
assert round(DEG, 1) == 61.2


@figure("f1-09-arrows-that-stay", size=(FULL, 3.0), panels=2, kind="drawing",
        alt="Left: ten arrows of equal length from one point, and beside each a coloured arrow, where the matrix sends it. Most of them "
            "are turned a little toward one line. Right: two arrows of the fan. The green one, up and to the right, is its own image. "
            "The violet one, down and to the right, becomes shorter by a factor of 0.69 and keeps its direction.")
def arrows_that_stay(left, right):
    r = 1.75
    for c in (left, right):
        c.fixed = 1.0
        c.circle((0, 0), r, color="light", width=0.8)
        c.view(-2.55, 2.55, -2.0, 2.05)
    own = [DEG, DEG + 180, -45, 135]
    for a in [0, 30, 90, 105, 160, 180, 210, 270, 285, 340]:
        v = r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        left.arrow((0, 0), v, color="muted", width=0.8)
        left.arrow((0, 0), M @ v, color="#B3471B", width=1.5)
        left.path([v, M @ v], color="muted", width=0.5, dash="dotted")
    left.text((-2.45, 1.85), "grey: before", pos="right", gap=0, color="muted")
    left.text((-2.45, 1.48), "red: after", pos="right", gap=0, color="#B3471B")
    left.caption = "most arrows turn"
    for a in own:
        v = r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        right.line((0, 0), v, color="light")
    for a, colour, factor in ((DEG, KEEP, 1.0), (-45, OTHER, 0.69)):
        v = r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        assert np.allclose(M @ v, factor * v)
        right.arrow((0, 0), v, color="muted", width=0.8)
        right.arrow((0, 0), M @ v, color=colour, width=2.4)
    v = r * np.array([math.cos(math.radians(DEG)), math.sin(math.radians(DEG))])
    right.text(v, "times 1", pos="above right", gap=2, color=KEEP)
    right.text((1.25, -1.25), "times 0.69", pos="above right", gap=2, color=OTHER)
    right.caption = "two directions stay"
