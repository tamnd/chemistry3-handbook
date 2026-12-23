"""Q1, Chapter 9, fig:nud-floor. The box with a flat floor and with a tilted one, and the levels of the flat box."""

from _q1_09 import E1, GREY, INK, KINETIC, NEAR, TILT, area, frame, level, page, text, walls

from chb.figlib import figure

H = 2.7
assert 0.5 < TILT / E1 < 0.56


@figure("q1-09-floor-with-a-tilt", size=(NEAR, H), kind="graph",
        alt="Two boxes of the length 1 nm. The left one has a flat floor. The floor of the right one rises evenly from 0 at the left wall to 0.2 eV at the right wall. Grey lines at 0.376 and 1.504 eV are the levels of the flat box.")
def floor(c):
    page(c, NEAR, H)
    for x0, high, words in ((1.6, 0.0, "a flat floor"), (7.6, TILT, "a tilted floor")):
        f = frame(c, (0, 1), (0, 1.75), (x0, 1.05, x0 + 4.2, 5.9))
        walls(c, x0, x0 + 4.2, 1.05, 6.05)
        for n in (1, 2):
            level(c, x0, x0 + 4.2, f(0, n * n * E1)[1], GREY, 1.2)
            text(c, *f(0.5, n * n * E1), f"$E_{n} = {n * n * E1:.3f}$ eV", INK, "above", gap=3)
        if high:
            area(c, f, [(0, 0), (1, 0), (1, high)], KINETIC, 0.75)
            c.segment(f(0, 0), f(1, high), color=KINETIC, width=1.8)
            text(c, *f(0.6, 0.12), "0.2 eV", KINETIC, "above left", gap=2)
        else:
            c.segment(f(0, 0), f(1, 0), color=KINETIC, width=1.8)
        text(c, x0 + 2.1, 0.45, words)
    c.arrow((1.0, 1.05), (1.0, 6.0), color=INK, width=0.8)
    text(c, 0.75, 6.0, "$E$", INK, "below left", gap=1)
