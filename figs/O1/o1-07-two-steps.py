"""O1, Chapter 7, fig:hil-two-steps. 2-Bromo-2-methylpropane in water with ethanol: a first pass at 93 kJ/mol, a shallow valley and a second pass."""

import math

from _o1_07 import GREY, HILL, KB, PLANCK, R, frame, level, number, page, way

from chb.figlib import FULL, figure

RATE, KELVIN = 1.01e-2, 328.15                              # 1/s at 55 °C, bateman1940
FIRST = R * KELVIN * math.log(KB * KELVIN / PLANCK / RATE)
assert f"{FIRST:.0f}" == "93"
VALLEY, SECOND = FIRST - 3 * 7, FIRST - 6                     # the valley is drawn three times deeper than the guess of 7


@figure("o1-07-two-steps", size=(FULL, 3.0), kind="energy-profile",
        alt="A profile with two passes. From the bromide up to the first pass, 93 kilojoule per mole, down into a small valley with the cation and the bromide ion, over "
            "a slightly lower second pass, where water comes in, and down to the alcohol with a hydrogen ion and a bromide ion.")
def steps(c):
    page(c, FULL, 3.0)
    k, y0 = 0.043, 1.85
    frame(c, 0.5, 0.75, 13.2, 6.95, "progress", "")
    c.text((0.65, 7.05), "energy", pos="right", gap=0)
    ys = [y0, y0 + k * FIRST, y0 + k * VALLEY, y0 + k * SECOND, y0 - 0.35]
    way(c, (1.8, 5.0, 7.2, 9.2, 12.1), ys, half=0.8)
    level(c, 2.6, 5.6, ys[0])
    number(c, 5.0, ys[0], ys[1], "93 kJ/mol", colour=HILL, at=0.35)
    c.text((5.0, ys[1]), "first pass", pos="above", gap=4)
    c.text((9.2, ys[3]), "second pass: water comes in", pos="above", gap=4)
    c.label((1.75, ys[0]), r"\mathrm{(CH_3)_3C{-}Br}", pos="below", gap=4)
    c.label((7.3, ys[2]), r"\mathrm{(CH_3)_3C^+ + Br^-}", pos="below", gap=4)
    c.text((7.3, ys[2] - 0.85), "the intermediate", pos="center", color=GREY)
    c.label((11.5, ys[4]), r"\mathrm{(CH_3)_3C{-}OH + H^+ + Br^-}", pos="below", gap=4)
