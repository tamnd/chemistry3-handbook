"""O1, Chapter 14, fig:map-one-in-full. Card 17: the two bromides on their chairs, and the two ways over the pass."""

import numpy as np
import yaml
from _o1_14 import page, state, step, words

from chb.figlib import FULL, figure

H = 3.55


def chair(c, x, y, size):
    """The trans bromide: both groups lie flat. The bonds of the ring opposite the C-Br bond are drawn strong. The places are
    those of the record cis-bromide-and-methoxide, with bromine on the outward bond."""
    xy = yaml.safe_load(open("mechanisms/cis-bromide-and-methoxide.yaml", encoding="utf-8"))["states"][0]["xy"]
    at = {n: np.array([x, y]) + size * np.asarray(p) for n, p in xy.items()}
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (4, 8), (8, 9), (8, 10), (8, 11)):
        strong = {a, b} in ({2, 3}, {5, 6})
        c.segment(at[a], at[b], color="accent" if strong else "ink", width=2.0 if strong else 0.9)
    q = at[1] + 0.8 * size * np.array([-0.93, -0.27])
    c.segment(at[1], q, color="ink", width=0.9)
    words(c, q[0] - 0.22, q[1] - 0.05, "Br", "#5C0A0A")
    h = at[1] + size * np.array([0, 0.8])
    c.segment(at[1], h, color="ink", width=0.9)
    words(c, h[0], h[1] + 0.2, "H")
    return at


def curve(c, points, colour):
    """A smooth line through valleys and passes: between two of them it runs like a half wave."""
    for (x0, y0), (x1, y1) in zip(points, points[1:], strict=False):
        t = np.linspace(0, 1, 40)
        c.path(list(zip(x0 + t * (x1 - x0), y0 + (y1 - y0) * (1 - np.cos(np.pi * t)) / 2, strict=True)), color=colour, width=1.5)


@figure("o1-14-one-solved-in-full", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Above on the left the cis bromide on its chair: bromine stands upright, the large group lies flat, and three curved "
            "arrows show the step: methoxide takes the hydrogen atom that hangs down from the next carbon atom, a double bond is "
            "made, and bromide leaves upwards. On the right the trans bromide: bromine lies flat, and opposite its bond there "
            "are only two bonds of the ring, drawn strong. Below, a sketch of the two hills. The way of the cis bromide goes over one pass. The way of "
            "the trans bromide first climbs to a high valley, the chair turned over, and then over a higher pass. Both end in "
            "the same valley, 4-tert-butylcyclohexene and bromide.")
def one_in_full(c):
    page(c, FULL, H)
    m = step("cis-bromide-and-methoxide")
    state(c, m, 1, 0.3, 6.9, bond=0.92)
    words(c, 3.3, 8.55, "cis", "series1")
    words(c, 3.7, 4.95, "a hydrogen atom exactly opposite", "mutedtext")
    chair(c, 9.7, 6.95, 0.9)
    words(c, 10.6, 8.55, "trans", "series2")
    words(c, 10.3, 4.95, "only bonds of the ring opposite", "mutedtext")
    c.segment((0.2, 4.6), (13.2, 4.6), color="light", width=0.8)
    curve(c, [(0.6, 1.35), (3.0, 3.1), (5.6, 0.4)], "series1")
    curve(c, [(7.2, 1.2), (8.6, 3.0), (9.7, 2.35), (11.0, 4.1), (12.9, 0.4)], "series2")
    words(c, 0.4, 0.95, "cis", "series1", "right")
    words(c, 3.0, 3.4, "the step", "mutedtext")
    words(c, 7.0, 0.8, "trans", "series2", "right")
    words(c, 9.7, 1.95, "chair turned over", "mutedtext")
    words(c, 11.2, 4.3, "the step", "mutedtext", "right")
    for x in (4.6, 11.8):
        words(c, x, 0.3, "alkene", "mutedtext")
