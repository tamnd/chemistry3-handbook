"""Q2, Chapter 11, fig:chg-dipole-set. The dipole moment of the cloud of three molecules in four sets, with the measured values."""

from _q2_11 import FULL, GRADIENT, HYBRID, LOW, MU, SETS, SET_NAME, computed, dipole, graph, measured, page, spread, words

from chb.figlib import figure


@figure("q2-11-dipole-hardly-moves", size=(FULL, 2.6), kind="graph",
        alt="Three nearly flat lines over four sets, formaldehyde above, water in the middle and methanol below. A filled dot to the right of each line is the measured value.")
def fig(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.4, 1.1, 10.7, 5.5), (-0.25, 4.0), (0, 3), [], [0, 1, 2, 3], "", "dipole moment, D")
    for i, b in enumerate(SETS):
        words(c, f(i, 0)[0], 0.75, SET_NAME[b])
    words(c, f(3.8, 0)[0], 0.75, "measured")
    for (s, color), y in zip((("formaldehyde", LOW), ("water", HYBRID), ("methanol", GRADIENT)), spread([f(0, MU[s])[1] for s in ("formaldehyde", "water", "methanol")], 0.5)):
        d = [dipole(s, b) for b in SETS]
        c.path([f(i, v) for i, v in enumerate(d)], color=color, width=1.6)
        computed(c, [f(i, v) for i, v in enumerate(d)], color=color)
        measured(c, [f(3.8, MU[s])])
        words(c, 10.95, y, s, pos="right", color=color)
