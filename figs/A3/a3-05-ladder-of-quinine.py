"""A3, Chapter 5, fig:glw-ladder. The way of one photon through a molecule of quinine, the long arrows to scale."""

from _a3_05 import FULL, GLOW, HEAT, IN, MARK, page, rungs, words

from chb.figlib import figure


@figure("a3-05-ladder-of-quinine", size=(FULL, 3.6), kind="drawing",
        alt="Two levels with fine rungs above each. A long violet arrow goes up from the lowest level to an upper rung of the "
            "upper level, 344 kilojoules for a mole. Short red steps go down to the lowest rung of the upper level. A long "
            "blue arrow goes down to an upper rung of the ground level, 266 kilojoules for a mole. Short red steps end on the "
            "lowest level.")
def fig(c):
    page(c, FULL, 3.6)
    up, down = 119627 / 347.5, 119627 / 450
    assert (round(up), round(down)) == (344, 266)
    k = 5.9 / up
    y0, top = 1.35, 1.35 + 5.9
    n = 5
    step = (top - y0 - k * down) / (2 * n - 2)
    y1 = top - (n - 1) * step
    rungs(c, 1.0, 9.9, y0, n + 1, step)
    rungs(c, 1.0, 9.9, y1, n + 1, step)
    c.arrow((2.4, y0), (2.4, top), color=IN, width=2.2)
    c.arrow((6.8, y1), (6.8, y1 - k * down), color=GLOW, width=2.2)
    for x0, y in ((3.0, top), (7.2, y1 - k * down)):
        stairs = [(x0, y)]
        for i in range(n - 1):
            stairs += [(x0 + 0.5 * (i + 1), y - i * step), (x0 + 0.5 * (i + 1), y - (i + 1) * step + (0.02 if i < n - 2 else 0.16))]
        c.path(stairs, color=HEAT, width=1.6, layer=MARK)
        c.arrow((x0 + 2.0, y - 3.2 * step), (x0 + 2.0, y - 4 * step), color=HEAT, width=1.6, layer=MARK)
    words(c, 2.6, 4.2, "in: 347.5 nm", "344 kJ/mol", pos="right", color=IN)
    words(c, 7.0, 4.2, "out: 450 nm", "266 kJ/mol", pos="right", color=GLOW)
    words(c, 10.1, top - 1.5 * step, "small steps,", "heat", pos="right", color=HEAT)
    words(c, 10.1, y0 + 2.5 * step, "small steps,", "heat", pos="right", color=HEAT)
    words(c, 5.4, y1 - 0.4, "it waits: 19 ns")
    c.arrow((0.55, y0), (0.55, 8.3), color="ink", width=0.9)
    words(c, 0.75, 8.5, "energy", pos="right")
    words(c, 5.4, 0.8, "ground level")
