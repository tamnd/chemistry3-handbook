"""P2, Chapter 11, fig:ele-work-and-heat. One reaction, two ways: all heat in a beaker, mostly work in a cell."""

from _p2_11 import BLUE, COPPER, ZINC, glass, liquid, plate
from _p2_11_gibbs import DG, DH

from chb.figlib import BACK, FULL, MAIN, figure, tint
from chb.figlib import physics as pl

COLOURS = "real"   # dark mode of the site keeps them


@figure("p2-11-work-and-heat", size=(FULL, 3.1), kind="drawing",
        alt="Left: a beaker of blue copper sulfate with grey zinc powder at the bottom and three wavy arrows of heat. "
            "Below it a bar for 218.7 kilojoules, all of it heat. Right: a cell of zinc and copper that drives a "
            "motor, and the motor lifts a weight. Below it a bar of the same length: 212.6 kilojoules of work and "
            "6.1 kilojoules of heat.")
def work_and_heat(c):
    # a beaker
    liquid(c, 2.0, 0.2, 5.0, 2.2)
    glass(c, 2.0, 0.2, 5.0, 2.9)
    c.path([(2.3, 0.22), (2.9, 0.45), (3.5, 0.62), (4.1, 0.45), (4.7, 0.22)], closed=True, fill=ZINC, width=0.5)
    for x in (2.7, 3.5, 4.3):
        c.path([(x + 0.13 * (-1) ** i, 3.1 + 0.2 * i) for i in range(5)], width=1.1, smooth=True)
        c.arrow((x + 0.13, 3.9), (x, 4.25), width=1.1)
    c.text((5.35, 1.0), "zinc powder in", pos="right", gap=0)
    c.text((5.35, 0.55), "copper sulfate", pos="right", gap=0)
    # a cell with a motor
    x0 = 10.0
    liquid(c, x0, 0.2, x0 + 1.5, 2.0, "muted", 0.9)
    liquid(c, x0 + 1.5, 0.2, x0 + 3.0, 2.0)
    glass(c, x0, 0.2, x0 + 3.0, 2.7)
    c.segment((x0 + 1.5, 0.2), (x0 + 1.5, 2.0), dash="dashed", width=0.9)
    plate(c, x0 + 0.5, 0.6, x0 + 0.75, 3.0, ZINC)
    plate(c, x0 + 2.25, 0.6, x0 + 2.5, 3.0, COPPER)
    pl.wire(c, [(x0 + 0.62, 3.0), (x0 + 0.62, 3.7), (x0 + 4.0, 3.7)])
    pl.wire(c, [(x0 + 2.37, 3.0), (x0 + 2.37, 3.35), (x0 + 4.0, 3.35)])
    m = (x0 + 4.4, 3.52)
    c.circle(m, 0.45, width=1.1, fill=tint("muted", 0.8), layer=MAIN)
    c.text(m, "M")
    c.segment((m[0] + 0.45, m[1]), (m[0] + 1.35, m[1]), width=1.6, layer=BACK)
    c.path([(m[0] + 1.0, m[1] - 0.18), (m[0] + 1.35, m[1] - 0.18), (m[0] + 1.35, m[1] + 0.18), (m[0] + 1.0, m[1] + 0.18)],
           closed=True, width=0.9, fill=tint("muted", 0.6))
    s = m[0] + 1.18
    c.segment((s, m[1] - 0.18), (s, 1.5), width=0.9)
    c.path([(s - 0.35, 0.9), (s + 0.35, 0.9), (s + 0.25, 1.5), (s - 0.25, 1.5)], closed=True, width=0.9, fill=tint("ink", 0.6))
    c.arrow((s + 0.65, 1.0), (s + 0.65, 2.1), width=1.1)
    # the two ledgers, drawn to one scale
    k = 6.6 / -DH
    for x, parts in ((0.3, ((-DH, "heat 218.7 kJ", 0.75),)), (9.2, ((-DG, "work 212.6 kJ", 1.0), (DG - DH, "", 0.75)))):
        for value, words, shade in parts:
            c.path([(x, -1.35), (x + k * value, -1.35), (x + k * value, -0.65), (x, -0.65)], closed=True, width=0.9,
                   fill=None if shade == 1.0 else tint(BLUE, 0) if shade == 0 else tint("ink", shade))
            if words:
                c.text((x + k * value / 2, -1.0), words)
            x += k * value
    c.segment((9.2 + 6.51, -0.65), (9.2 + 6.51, -0.45), width=0.6)
    c.text((9.2 + 6.6, -0.25), "heat 6.1 kJ", pos="left", gap=0)
