"""P1, Chapter 9, fig:bon-three-depths. One valley and three values of its depth: the curve, the cold molecule, the gas."""

import numpy as np
from _p1_09 import ENERGY, MARK, PULL, PUSH, energy_at, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FLOOR, COLD, ROOM = 458, 432, 436                      # kJ/mol, from the text: the curve, liu2009, the tables
assert round(energy_at(74.14)) == -FLOOR and round(ENERGY["H2"]) == ROOM and (FLOOR - COLD, ROOM - COLD) == (26, 4)
_inside = [d for d in np.arange(50, 120, 0.05) if energy_at(d) <= -COLD]
SWING = (min(_inside), max(_inside))                   # pm, where the curve crosses the lowest state


@figure("p1-09-three-depths", size=(FULL, 3.3), kind="graph",
        alt="The curve of energy against the distance of two hydrogen nuclei, with the floor at minus 458 kJ/mol. A line in "
            "the valley, 26 above the floor, is the lowest state of the molecule. Three arrows to the right of the curve: "
            "458 from the floor to the edge, 432 from the lowest state to the edge, and 436 from the lowest state to 4 above "
            "the edge.")
def three_depths(c):
    f = ph.Frame(c, (30, 270), (-480, 50), box=(0, 0, 6.4, 6.9))      # the arrows stand to the right of the graph
    f.axes("d", "E", "pm", "kJ/mol", xticks=(50, 100, 150, 200, 250), yticks=(-400, -300, -200, -100, 0), grid=False)
    ds = [d for d in np.arange(40, 262, 0.5) if energy_at(d) <= 45]
    low = [d for d in ds if SWING[0] <= d <= SWING[1]]
    c.polygon([f(SWING[0], -COLD), *[f(d, energy_at(d)) for d in low], f(SWING[1], -COLD)], fill=tint(MARK, 0.75), color="none", width=0)
    f.curve((ds, [energy_at(d) for d in ds]), color=MARK)
    c.path([f(30, 0), f(470, 0)], color="muted", width=0.7, dash="dashed")
    c.path([f(74.14, -FLOOR), f(308, -FLOOR)], color="muted", width=0.7, dash="dashed")
    c.segment(f(SWING[0], -COLD), f(SWING[1], -COLD), color=PULL, width=1.8)
    c.path([f(SWING[1], -COLD), f(438, -COLD)], color="muted", width=0.7, dash="dashed")
    c.text(f(148, -COLD), "lowest state", pos="above", gap=2, color=PULL)
    c.text(f(258, 0), "edge", pos="above", gap=2)
    for x, start, end, value, words, colour in ((300, -FLOOR, 0, FLOOR, ("the curve",), "ink"), (364, -COLD, 0, COLD, ("a cold", "molecule"), PULL),
                                                (430, -COLD, ROOM - COLD, ROOM, ("the gas", "at 25 °C"), PUSH)):
        c.arrow(f(x, start), f(x, end), color=colour, width=1.5)
        c.text(f(x, -170), str(value), pos="right", gap=3, color=colour)
        for k, w in enumerate(words):
            c.text(f(x, -205 - 32 * k), w, pos="right", gap=3, color=colour, size="footnotesize")
