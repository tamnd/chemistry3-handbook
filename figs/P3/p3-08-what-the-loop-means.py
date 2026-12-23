"""P3, Chapter 8, fig:fug-loop-means. The parts of a line of van der Waals at 0.85 of the critical temperature."""

import math

from _p3_08 import GREY, HEAT, MATTER, WORK, P, dot, line, note, page, physics, turns, waals, words

from chb.figlib import FULL, figure

T = 0.85


@figure("p3-08-what-the-loop-means", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="One cold line with a flat level. Blue: the liquid, to the left of the level. Orange: from there down to the lowest point, a liquid that should boil; and from the highest "
            "point down to the level on the right, a gas that should have drops. Red and dashed: the rising piece between them, which cannot exist. Blue again: the gas.")
def means(c):
    page(c, FULL, 3.1)
    p, vl, _, vg = waals(T)
    a, b = turns(T)
    f = physics.Frame(c, (math.log(0.45), math.log(8)), (0, 1.15), box=(0.9, 1.0, 9.3, 7.0))
    f.axes("", "", "", "", xticks=(), yticks=(), grid=False)
    def piece(v0, v1, col, dash="solid"):
        line(c, f, [(math.log(v), P(v, T)) for v in (v0 * (v1 / v0) ** (k / 200) for k in range(201))], col, 2.2, dash)
    piece(0.45, vl, WORK)
    piece(vl, a, MATTER)
    piece(a, b, HEAT, "dashed")
    piece(b, vg, MATTER)
    piece(vg, 8, WORK)
    c.segment(tuple(f(math.log(vl), p)), tuple(f(math.log(vg), p)), color="ink", width=1.0)
    for v in (vl, vg):
        dot(c, f(math.log(v), p), "ink", 0.09)
    for v in (a, b):
        dot(c, f(math.log(v), P(v, T)), GREY, 0.07, hollow=True)
    def at(v):
        return tuple(f(math.log(v), P(v, T)))
    words(c, 1.75, 6.55, "liquid", WORK, pos="right")
    words(c, at(5.6)[0], at(5.6)[1] + 0.45, "gas", WORK)
    words(c, f(math.log(1.9), 0)[0] + 0.55, f(0, p)[1] - 0.34, "boiling level")
    note(c, at(0.605), (2.6, 1.55), "a liquid that should boil", "right", MATTER)
    note(c, at(2.45), (6.0, 5.55), "a gas that should have drops", "right", MATTER)
    note(c, at(1.02), (4.55, 6.45), "a squeeze lowers the pressure: impossible", "right", HEAT)
    words(c, 0.2, 7.45, "pressure", "mutedtext", pos="right")
    words(c, 5.0, 0.45, "volume")
