"""P6, Chapter 8, fig:qui-too-quiet. Copper in the cold against one step, on two scales of powers of ten."""

from _p6_08 import COPPER, COPPER_EDGE, CUBE, FACTOR, FULL, MANY, MEASURED, SMALL, WAY, arrow, atoms_of_copper, einstein, line_of, logs, page, words

from chb.figlib import figure


@figure("p6-08-too-quiet", size=(FULL, 3.4), kind="graph",
        alt="Temperature from 8 to 150 kelvin, heat from ten to the minus 7 to 100, both by powers of ten. The dots of copper lie on a "
        "straight line from 0.05 at 10 kelvin upwards and bend near 40. The line of one step falls steeply to eight parts in ten million "
        "at 10 kelvin.")
def f(c):
    page(c, FULL, 3.4)
    at, g = logs(c, (1.6, 1.35, 12.9, 7.8), 0.9, 2.18, -7, 2, (10, 20, 50, 100), "$T$ / K", "heat of the atoms in J/(K mol)")
    line_of(c, at, lambda t: CUBE * (t / COPPER_EDGE) ** 3, 8.2, 60, WAY, width=1.4, dash="dashed")
    line_of(c, at, lambda t: einstein(236, t), 9.05, 150, FACTOR, width=1.9)
    for t, _ in COPPER:
        if 10 <= t <= 150:
            c.circle(tuple(at(t, atoms_of_copper(t))), 0.085, color=MEASURED, fill=MEASURED, width=0.5)
    words(c, *at(9.2, 0.9), "measured", pos="right")
    words(c, *at(56, 45), "$T^3$", pos="left", color=WAY)
    words(c, *at(21, 0.0011), "one step of 236 K", pos="right", color=FACTOR)
    arrow(c, at(10, 0.026), at(10, 1.7e-6), color=MANY, width=1.2)
    words(c, *at(10.15, 6e-3), "a factor", pos="right", size=SMALL, color=MANY)
    words(c, *at(10.15, 1.9e-3), "of 60,000", pos="right", size=SMALL, color=MANY)
    assert 60e3 < atoms_of_copper(10) / einstein(235.745, 10) < 64e3, atoms_of_copper(10) / einstein(235.745, 10)
