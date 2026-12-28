"""T6, Chapter 2, fig:rfd-error-good-fit. The wrong idea of the good fit: the first-order curve through the nine early readings, its later part dashed, and the five later readings."""

from _t6 import GREY, WRONG, cross, curve, hook, mol, page, plot, says, words
from _t6_02 import EARLY, K1, LATE, ONE, law, readings

from chb.figlib import FULL, figure


@figure("t6-02-error-good-fit", size=(FULL, 3.2), kind="graph",
        alt="A curve passes through nine rings up to 24 minutes. Its dashed later part falls to 0.03 at 200 minutes. Five later "
            "rings lie far above it, from 0.50 to 0.20. A mark shows the place where the readings stopped.")
def views(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.4, 1.5, 12.6, 6.7), (0, 210), (0, 1), (0, 24, 50, 100, 150, 200), (0, 0.25, 0.5, 0.75, 1), "time, min", "concentration, mol/L", ytick=lambda v: f"{v:g}")
    f = law(1, K1)
    curve(c, at, f, 0, 24, colour=ONE, width=2.2)
    curve(c, at, f, 24, 210, colour=ONE, width=1.4, dash="dashed")
    readings(c, at, EARLY)
    readings(c, at, LATE, colour=WRONG, r=0.11)
    c.segment(at(24, 0), at(24, 0.62), color=GREY, width=0.8, dash="dotted")
    words(c, *at(30, 0.93), "the law fits all nine", pos="right", colour=ONE)
    hook(c, *at(26.5, 0.93))
    words(c, *at(100, 0.55), "what came", pos="right", colour=WRONG)
    words(c, *at(37, 0.13), "what the law says", pos="right", colour=ONE)
    cross(c, *at(96, 0.55))
    says(c, 13.2, 0.35, "invented readings")
