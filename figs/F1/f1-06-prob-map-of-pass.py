"""F1, Chapter 6, fig:var-prob-map-of-pass and its answer. The map of the two hollows and the pass, and the atoms at its flat points."""

import math

from _f1_06 import HOLD_T, SURF

from chb.figlib import FULL, WIDE, figure, tint
from chb.figlib import physics as ph


def f(x, y):
    return (x * x - 1) ** 2 + 1.6 * y * y


def contour(level, n=160):
    """The lines f = level, each as a list of points, by solving for y."""
    root = math.sqrt(level)
    out, inn = math.sqrt(1 + root), math.sqrt(1 - root) if root < 1 else None
    lines = []
    for a, b in ([(-out, out)] if inn is None else [(-out, -inn), (inn, out)]):
        xs = [(a + b) / 2 - (b - a) / 2 * math.cos(math.pi * i / n) for i in range(n + 1)]
        up = [(x, math.sqrt(max(0.0, level - (x * x - 1) ** 2) / 1.6)) for x in xs]
        lines.append(up + [(x, -y) for x, y in reversed(up)])
    return lines


assert all(abs(f(*q) - v) < 1e-9 for v in (0.3, 1.4) for ring in contour(v) for q in ring)


@figure("f1-06-prob-map-of-pass", size=(WIDE, 2.45), kind="energy-profile",
        alt="A map with lines of equal height. Around the points minus 1 and 1 on the middle line lie closed rings, two hollows. Between them, at "
            "the origin, two lines cross like an X. Farther out the lines go round both hollows.")
def map_of_pass(c):
    g = ph.Frame(c, (-1.6, 1.6), (-1.05, 1.05), box=(0, 0, 8.6, 4.7))
    g.axes("", "", "", "", xticks=(-1, 0, 1), yticks=(-1, 0, 1), grid=False)
    for level in (0.1, 0.3, 0.6, 1.0, 1.4):
        for ring in contour(level):
            c.path([g(*q) for q in ring], closed=True, color=HOLD_T if level == 1.0 else SURF, width=1.5 if level == 1.0 else 0.9)
    c.text(g(0, 0.5), "1.4", pos="above", size="footnotesize", color=SURF, gap=2)
    c.text(g(0.0, 0.0), "1.0", pos="right", size="footnotesize", color=HOLD_T, gap=7)
    c.text((4.3, -0.95), "$x$", pos="center")
    c.text((-0.75, 2.35), "$y$", pos="center")


@figure("f1-06-ans-three-atoms", size=(FULL, 1.5), kind="mechanism",
        alt="Three rows of balls. Before: A stands apart, B and C touch. At the pass: B stands halfway between A and C, a little apart from "
            "both. After: A and B touch, and C stands apart.")
def three_atoms(c):
    colors = {"A": "#B3471B", "B": "#8A9199", "C": "#4C7391"}
    for x0, name, at in ((0.0, "before", (0.0, 2.7, 3.55)), (7.0, "at the pass", (0.0, 1.2, 2.4)), (13.2, "after", (0.0, 0.85, 3.55))):
        for a, x in zip("ABC", at, strict=True):
            c.circle((x0 + x, 1.6), 0.42, fill=tint(colors[a], 0.45), color="ink", width=0.9)
            c.text((x0 + x, 1.6), a, pos="center")
        if name == "at the pass":
            for a, b in ((0.45, 0.75), (1.65, 1.95)):
                c.segment((x0 + a, 1.6), (x0 + b, 1.6), width=1.2, dash="dotted")
        c.text((x0 + sum(at) / 3 if name == "at the pass" else x0 + 1.8, 0.55), name, pos="center")
    for a, b in ((4.6, 6.0), (10.2, 11.6)):
        c.arrow((a + 0.1, 1.6), (b + 0.2, 1.6), color=HOLD_T, width=1.6)
