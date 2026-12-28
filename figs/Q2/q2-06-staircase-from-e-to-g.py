"""Q2, Chapter 6, fig:ens-staircase. The steps from E to G for one mole of water vapour, to scale."""

from _q2_06 import FLY, FULL, GREY, HYBRID, SHAKE, SMALL, TURN, figure, graph, page, stair, words
from _q2_06_runs import climb, gas

H = 3.0
W = climb(gas("water-tzvp"))
STEPS = ((W["zero"], SHAKE, "zero point"), (W["heat"], TURN, "heat"), (W["push"], FLY, "$pV$"), (-298.15 * W["S"] / 1000, HYBRID, "$-TS$"))


@figure("q2-06-staircase-from-e-to-g", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    g = graph(c, (1.3, 1.2, 12.9, 6.6), (0, 11.6), (0, 80), [], [0, 20, 40, 60, 80], "", "kJ/mol above the bottom of the valley")
    y, x = 0.0, 0.2
    for i, s in enumerate(("$E$", "$E_0$", "", "$H$", "$G$")):
        c.segment(g(x, y), g(x + 0.9, y), width=2.2)
        if s:
            words(c, g(x + 0.45, 0)[0], g(0, y)[1] + 0.33, s)
        if i < 4:
            v, color, name = STEPS[i]
            a, b = g(x + 0.9, y), g(x + 2.35, y + v)
            stair(c, a[0], b[0], a[1], b[1], color)
            words(c, (a[0] + b[0]) / 2, min(a[1], b[1]) - 0.35 if i < 3 else (a[1] + b[1]) / 2, "" if i == 3 else f"{v:+.1f}".replace("-", "$-$"), size=SMALL, color=color)
            if i == 3:
                words(c, (a[0] + b[0]) / 2 + 0.15, (a[1] + b[1]) / 2, f"{v:.1f}".replace("-", "$-$"), pos="right", size=SMALL, color=color)
            words(c, (a[0] + b[0]) / 2, 0.8, name, color=color)
            y += v
            x += 2.35
    words(c, 6.73, 0.25, "one mole of water vapour at 298.15 K and 1 bar, B3LYP-D4 and def2-TZVP", size=SMALL, color=GREY)
