"""M2, Chapter 1, fig:cub-caesium. The cell of caesium chloride, and why its lattice is P."""

import itertools
import math

from _m2_01 import CELL, FULL, GREY, TWO, W, WRONG, Scene, cross, page, panels, words
from chb.figlib import figure

EDGE = float(CELL["9008789"]["a_pm"])
HALF = EDGE * math.sqrt(3) / 2
assert (EDGE, round(HALF, 1)) == (412.3, 357.1)


@figure("m2-01-caesium-chloride-cell", size=(FULL, 2.55), kind="crystal",
        alt="Left: a cube with chloride ions on the eight corners and a caesium ion in the centre; a line from a corner to the centre has the length 357 pm, and the edge is 412 pm. Right: the same cube with an arrow from a chloride ion on a corner to the caesium ion in the centre, and a cross: the step leads to another ion.")
def f(c):
    page(c, FULL, 2.55)
    x = panels(c, (0.05, 6.75, W - 0.05), 0.1, 5.8, ("half of the diagonal", "no step of the lattice"))
    for n, m in enumerate(x):
        s = Scene(c, (m, 3.3), 3.3, 24, 15)
        s.box()
        for p in itertools.product((0, 1), repeat=3):
            s.ball(p, "Cl", 0.095, show="none")
        s.ball((0.5, 0.5, 0.5), "Cs", 0.075, show="none")
        if n == 0:
            s.line((0, 0, 1), (0.5, 0.5, 0.5), TWO, 2.0, n=8)
        s.paint()
        if n == 0:
            q = s.on((0.25, 0.25, 0.75))
            c.text((q[0] + 0.35, q[1] + 0.32), rf"\strut {HALF:.0f} pm", color=TWO, gap=0)
            c.arrow(s.on((0, 0, 0)) + (0, -0.5), s.on((1, 0, 0)) + (0, -0.5), both=True, color="muted", width=0.8)
            words(c, m - 1.0, 0.55, f"{EDGE:.0f} pm", GREY)
        else:
            a, b = s.on((0, 0, 1)), s.on((0.5, 0.5, 0.5))
            d = (b - a) / math.dist(a, b)
            c.arrow(a + 0.36 * d, b - 0.3 * d, color=TWO, width=2.0)
            cross(c, m - 1.75, 0.55, 0.15)
            words(c, m + 0.25, 0.55, "chloride meets caesium", WRONG)
    assert W > 13
