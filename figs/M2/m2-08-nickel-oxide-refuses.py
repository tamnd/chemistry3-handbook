"""M2, Chapter 8, fig:mse-nickel. The count says a half-full band; the measured solid has a gap of 3.7 eV."""

from _m2_08 import ANTI, FULL, axis, figure, page, rungs, say


@figure("m2-08-nickel-oxide-refuses", size=(FULL, 2.9), kind="graph",
        alt="Left, the count: a wide full band and above it a narrow band that is half full. Right, the measurement: a full band and an empty band with a gap of 3.7 electronvolts between them.")
def refuses(c):
    page(c, FULL, 2.9)
    axis(c, 0.8, 1.3, 6.4)
    rungs(c, 3.2, 2.4, 1.3, 2.7, 1, n=8)
    rungs(c, 3.2, 2.4, 4.0, 5.2, 0.5, n=8)
    say(c, 4.6, 4.6, "upper d orbitals,", "half full", pos="right")
    say(c, 3.2, 0.6, "the count: a metal")
    rungs(c, 9.3, 2.4, 1.3, 2.9, 1, n=8)
    rungs(c, 9.3, 2.4, 5.1, 6.2, 0, n=8)
    c.path([(9.3, 3.0), (9.3, 5.0)], color=ANTI, width=1.1, arrow="<->")
    say(c, 9.5, 4.0, "3.7 eV", pos="right", color=ANTI)
    say(c, 9.3, 0.6, "the solid: an insulator")
