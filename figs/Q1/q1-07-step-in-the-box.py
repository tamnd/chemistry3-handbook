"""Q1, Chapter 7, fig:gue-step. The box with a step in its floor, and the lowest function of the plain box over it."""

from _q1_07 import FULL, GREY, INK, KINETIC, POTENTIAL, TOTAL, area, block, frame, np, page, psi, text

from chb.figlib import figure

H = 2.9


@figure("q1-07-step-in-the-box", size=(FULL, H), kind="graph",
        alt="Above: a dashed hill, the lowest function of the plain box, symmetric about the middle. Below: a box whose floor lies at 0 in the left half and at 2 in the right half, on an axis of the energy in units of the "
            "lowest level.")
def step(c):
    page(c, FULL, H)
    x0, x1 = 2.4, 10.4
    f = frame(c, (0, 1), (0, 1.5), (x0, 4.3, x1, 6.9))
    c.path([f(x, psi(1, x)) for x in np.linspace(0, 1, 161)], color=TOTAL, width=1.5, dash="dashed")
    c.segment(f(0, 0), f(1, 0), color=GREY, width=0.6)
    c.segment((f(0.5, 0)[0], 0.9), f(0.5, 1.5), color=GREY, width=0.6, dash="dotted")
    text(c, 10.95, 5.5, "even on", INK, "right", gap=0)
    text(c, 10.95, 5.05, "both sides", INK, "right", gap=0)
    g = frame(c, (0, 1), (0, 3), (x0, 0.9, x1, 3.6))
    area(c, g, [(0.5, 0), (0.5, 2), (1, 2), (1, 0)], KINETIC, 0.85)
    c.path([g(0, 0), g(0.5, 0), g(0.5, 2), g(1, 2)], color=POTENTIAL, width=2.0)
    for a, b in ((x0 - 0.25, x0), (x1, x1 + 0.25)):
        block(c, a, 0.9, b, 7.0)
    for t in (0, 1, 2, 3):
        c.tick((x0 - 0.25, g(0, t)[1]), (1, 0))
        text(c, x0 - 0.25, g(0, t)[1], f"{t}", INK, "left", gap=3)
    text(c, 0.3, 2.2, "$V/E_1$", INK, "right", gap=0)
    text(c, *g(0.25, 0.35), "costs nothing", INK)
    text(c, *g(0.75, 1), "costs $2E_1$", INK)
    text(c, x0, 0.4, "wall", INK)
    text(c, x1, 0.4, "wall", INK)
