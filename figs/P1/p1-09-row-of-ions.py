"""P1, Chapter 9, fig:bon-row-of-ions. A row of ions: who pulls and who pushes the one in the middle, and the sum."""

import math

from _p1_09 import MARK, PULL, PUSH, anion, cation

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them


@figure("p1-09-row-of-ions", size=(FULL, 3.4), panels=2, cols=1, share=False, kind="graph",
        alt="Above, a row of nine ions with the signs in turn and a sodium ion in the middle. Arcs from the middle: the "
            "neighbour at d pulls with 1, the one at 2d pushes with one half, the next pulls with one third, the next "
            "pushes with one quarter. Below, the sum for both sides after 1 to 16 steps: 2, 1, 1.67, 1.17 and so on, up "
            "and down around a line at 1.386, closer with each step.")
def row_of_ions(a, b):
    for k in range(-4, 5):
        (anion if k % 2 else cation)(a, 1.35 * k, 0, r=0.5 if k % 2 else 0.34)
    for k, words in ((1, "1"), (2, r"\tfrac12"), (3, r"\tfrac13"), (4, r"\tfrac14")):
        for s in (-1, 1):
            m, h, r = s * 1.35 * k / 2, 0.34 + 0.33 * k, 1.35 * k / 2
            colour = PULL if k % 2 else PUSH
            a.path([(m - r * math.cos(t), 0.42 + h * math.sin(t)) for t in (math.pi * i / 40 for i in range(41))], color=colour,
                   width=1.3, dash="solid" if k % 2 else "dashed")
            a.label((s * (1.35 * k + 0.24), 1.02), words, pos="center", color=colour, size="footnotesize")
    a.text((-6.3, 0), "...", pos="center")
    a.text((6.3, 0), "...", pos="center")
    b.aspect = "auto"
    f = ph.Frame(b, (0, 16), (0.8, 2.2), box=(0, 0, 12, 3.4))
    f.axes("N", "", "", "", xticks=range(0, 17, 2), yticks=(1.0, 1.5, 2.0), grid=False)
    total, at = 0.0, []
    for k in range(1, 17):
        total += 2 * (-1) ** (k + 1) / k
        at.append((k, total))
    b.path([f(0, 2 * math.log(2)), f(16, 2 * math.log(2))], color="muted", width=0.8, dash="dashed")
    b.path([f(*p) for p in at], color=MARK, width=0.9)
    for k, v in at:
        b.point(f(k, v), r=2.0, color=PULL if k % 2 else PUSH)
    b.text(f(1, 2), "sum after N neighbours on each side", pos="right", gap=8)
    b.text(f(16, 2 * math.log(2)), "1.386", pos="right", gap=8)
