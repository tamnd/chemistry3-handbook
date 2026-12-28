"""The wrong idea, more heat gives more of the solid, beside what happens to a solid that is not the lowest one."""

from _m2_making import *


@figure("m2-12-error-more-heat-always-helps", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Two graphs of the amount of the wanted solid against the heat. Left, with a red cross: the line rises on and on. Right, with a hook: the line rises, reaches a top and falls to nothing, while a dashed line for another solid rises.")
def error(c):
    page(c, FULL, 2.35)
    for x, t in ((0.9, "the idea"), (7.6, "a solid that is not the lowest one")):
        c.path([(x, 4.9), (x, 1.1), (x + 5.2, 1.1)], color=EDGE, width=1.2)
        words(c, x + 5.2, 0.7, "heat", "left")
        words(c, x - 0.1, 5.2, "amount", "right")
        words(c, x + 2.6, 0.25, t, colour="mutedtext")
    c.path([(0.9 + 5.0 * k / 40, 1.1 + 3.4 * (k / 40) ** 1.5) for k in range(41)], color=TEAL, width=2.4)
    words(c, 3.9, 4.3, "the wanted solid", "left", TEAL)
    cross(c, 5.9, 5.3, 0.22)
    bump = lambda s: 3.0 / (1 + math.exp(-(s - 1.3) / 0.28)) / (1 + math.exp((s - 3.1) / 0.25))
    c.path([(7.6 + 5.0 * k / 60, 1.1 + bump(5.0 * k / 60)) for k in range(61)], color=TEAL, width=2.4)
    c.path([(7.6 + 5.0 * k / 60, 1.1 + 3.0 / (1 + math.exp(-(5.0 * k / 60 - 3.1) / 0.25))) for k in range(61)], color=ROSE, width=1.8, dash="dashed")
    words(c, 9.8, 4.45, "the wanted solid", colour=TEAL)
    words(c, 12.9, 4.45, "another one", "left", ROSE)
    hook(c, 12.7, 5.3, 0.22)
