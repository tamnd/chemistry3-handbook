"""P8, Chapter 8: a cup of soap water, a ball in it, and the bend of a curve."""

from _p8_08 import CMC, EDGE, FLAT, FULL, LEFT, SEAT, cut, curve, figure, glass, math, page, panel, plot, pool, singles, words


@figure("p8-08-three-views-micelle", size=(FULL, 2.75), kind="three-views",
        alt="Three panels. You see: a cup with clear water. The particles: a ball of surfactants cut open, its heads outside in the "
            "water and its tails inside, with three single molecules beside it. The signs: the surface tension against the amount of "
            "soap falls, bends at the cmc and then stays nearly level.")
def three(c):
    page(c, FULL, 2.75)
    for k, t in enumerate(("You see", "The particles", "The signs")):
        panel(c, 0.15 + 4.45 * k, 0.75, 4.4 + 4.45 * k, 6.75, t)
    glass(c, 1.2, 1.5, 3.35, 5.3, 4.3)
    words(c, 2.28, 0.35, "clear water, and nothing else")
    pool(c, 4.75, 0.9, 8.7, 6.1, skin=False, light=0.9)
    cut(c, (6.75, 3.75), 18, length=1.0, r=0.14, core=0.1)
    singles(c, [(5.1, 1.5, 40), (8.3, 5.75, 200), (8.05, 1.35, 120)], length=0.6)
    words(c, 6.72, 0.35, "a crowd with its tails inside")
    at = plot(c, (9.75, 1.95, 12.9, 5.5), (2, 40), (30, 65), (), (), logx=True)
    f, g = (lambda x: LEFT[1] + LEFT[0] * math.log10(x)), (lambda x: FLAT[1] + FLAT[0] * math.log10(x))
    curve(c, at, f, 2.2, 8.32, EDGE, 2.0, log=True)
    curve(c, at, g, 8.32, 38, EDGE, 2.0, log=True)
    p = at(CMC, 30)
    c.segment(p, at(CMC, 41), color=SEAT, width=1.2, dash="dashed")
    words(c, p[0], p[1] - 0.3, r"$c_\mathrm{cmc}$")
    words(c, 11.6, 1.2, r"soap, $\log c$", colour="mutedtext")
    words(c, 10.0, 5.6, r"$\gamma$")
    words(c, 11.15, 0.35, "a bend gives it away")
