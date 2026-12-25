"""O3, Chapter 13: misconception walk on the line."""

from _o3_13 import (
    IN,
    INK,
    OUT,
    STEPS,
    Land,
    cross,
    hook,
    lines,
    page,
    physics,
    profile,
    road,
    rolled,
    words,
)
from chb.figlib import FULL, figure


@figure("o3-13-misconception-walk-on-the-line", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left: a person walks on a rope that has the form of a hill, with nothing beside it. Right: a map of a bent valley, "
            "where a ball rolls and swings from side to side. The left picture has a cross and the right one a hook.")
def misconception_walk_on_the_line(c):
    page(c, FULL, 2.0)
    profile(c, [(0.5, 1.6), (3.0, 3.3), (5.6, 1.3)], INK, 1.8)
    physics.person(c, (2.0, 2.68), 1.25, arm=0.0, color=INK)
    c.segment((1.0, 3.55), (3.0, 3.65), color=OUT, width=1.2)
    cross(c, 0.5, 4.4)
    words(c, 0.85, 4.4, "a walk on the line", pos="right")
    words(c, 3.0, 0.4, "nothing beside the line", "mutedtext")
    m = Land(c, road, (0.95, 3.2), (0.95, 3.2), (8.0, 0.85, 3.9, 3.9), STEPS, n=60)
    w, end = rolled(50, 15)
    assert end == "through"
    m.way(w, "1", 1.4)
    p = m(*w[len(w) // 3])
    c.circle(p, 0.17, fill=IN, color="white", width=0.8, layer=3)
    hook(c, 6.6, 4.4)
    lines(c, 6.6, 3.5, ["a ball", "in a land"])
    words(c, 9.95, 0.4, "seen from above", "mutedtext")
