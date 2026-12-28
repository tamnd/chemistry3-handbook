"""Conductivity of salt against 1/T for a pure crystal and for three amounts of foreign ions. The moving twin is interactive/two-slopes."""

from _m2_vac import *

TS = (1000, 900, 800, 700, 600, 500)


@figure("m2-09-two-slopes", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Log paper with the conductivity against the temperature, spaced as one over T. A steep dashed line belongs to a pure crystal. Three lines leave it, one after the other, towards the cold and go on with a smaller slope: with 100 foreign ions in a million near 1000 kelvin, with 10 near 840 kelvin, with 1 near 730 kelvin.")
def slopes(c):
    page(c, FULL, 3.1)
    at = plot(c, 1.5, 1.25, 9.3, 5.7, (0.92, 2.02), (-10, 1), [1000 / t for t in TS], [-10, -8, -6, -4, -2, 0], "temperature in K", "conductivity × T, against pure salt at 1000 K",
              xwords=[str(t) for t in TS], ywords=[tens(k) for k in (-10, -8, -6, -4, -2, 0)])
    curve(c, at, lambda u: math.log10(current(1000 / u, 0)), 1000 / 1074, 2.0, GREY, 1.8, dash="dashed")
    for dirt, ink, t in ((1e-4, ROSE, "100"), (1e-5, AMBER, "10"), (1e-6, TEAL, "1")):
        curve(c, at, lambda u, d=dirt: math.log10(current(1000 / u, d)), 1000 / 1074, 2.0, ink, 2.2)
        words(c, 10.85, at(2.0, math.log10(current(500, dirt)))[1], t, "right", ink)
    words(c, 10.85, at(2.0, -2.1)[1], "foreign ions", "right", INK2)
    words(c, 10.85, at(2.0, -2.9)[1], "in a million:", "right", INK2)
    words(c, 10.85, at(2.0, math.log10(current(500, 0)))[1], "none", "right", GREY)
    words(c, *at(1.30, -5.6), "own faults, 1.86 eV", "center", GREY)
    words(c, *at(1.72, -2.15), "dirt, 0.80 eV", "center", ROSE)
    note(c, 1.5, 0.47, "model", "right")
