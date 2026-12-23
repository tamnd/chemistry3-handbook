"""A1, Chapter 5, fig:abt-will-it-work. The map of the constant and the concentration, with the height of the cliff as lines."""

import math

from _a1_05 import ANALYTE, BORIC, ETHANOIC, GREY, PRODUCT, STRUT, dot, height, page, will_map

from chb.figlib import FULL, figure

assert f"{height(BORIC[0], 0.05):.2f}" == "0.02" and abs(height(6, 0.01) - 0.42) < 0.01


@figure("a1-05-will-it-work", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="A map with the constant of the acid to the right and the concentration upwards. The upper left corner is green and marked with a dye. A band to the right of and below it is marked "
            "with a meter. The rest is grey. Ethanoic acid lies near the green line, boric acid far in the grey part.")
def work(c):
    page(c, FULL, 3.1)
    f = will_map(c, (1.75, 1.15, 13.0, 6.85))
    c.text(f(2.0, -0.7), STRUT + "with a dye", color=PRODUCT)
    c.text(f(2.0, -3.25), STRUT + "with a meter")
    c.text(f(9.6, -2.9), STRUT + "no titration in water")
    c.text(f(5.35, -0.18), STRUT + "2", pos="right", color=PRODUCT)
    c.text(f(7.2, -0.18), STRUT + "0.4", pos="right", color=GREY)
    for name, k in (("ethanoic acid", ETHANOIC[0]), ("boric acid", BORIC[0])):
        p = f(k, math.log10(0.05))
        dot(c, p, ANALYTE, 0.13)
        c.text(p, STRUT + name, pos="left", color=ANALYTE, gap=6)
