"""P6, Chapter 8, fig:qui-check-curves. Four solids without names. Do not show the answer."""

from _p6_08 import FACTOR, FULL, GREY, MANY, STEP_OF, STORE, THREE_R, WAY, curve, einstein, graph, named, page, words

from chb.figlib import figure

STEPS = (STEP_OF["Pb"], STEP_OF["Cu"], STEP_OF["Si"], 1300)


@figure("p6-08-check-lead-or-diamond", size=(FULL, 2.8), kind="graph",
        alt="Temperature from 0 to 600 kelvin, and four curves P, Q, S and U that rise to 3R."
        " They reach half of 3R at about 17, 79, 137 and 436 kelvin.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.3, 1.35, 12.9, 6.2), (0, 600), (0, 27), range(0, 601, 100), range(0, 26, 5), "$T$ / K", "heat in J/(K mol)")
    c.segment(g(0, THREE_R), g(600, THREE_R), color=GREY, width=1.0, dash="dashed")
    words(c, *g(596, THREE_R + 1.6), "$3R$", pos="left", color=GREY)
    for name, theta, color in zip("PQSU", STEPS, (MANY, WAY, STORE, FACTOR)):
        curve(c, g, lambda t, s=theta: einstein(s, t), 3, 600, color, width=1.8)
        x = 0.335 * theta
        named(c, *(g(x, THREE_R / 2) + (0.36, -0.05)), name, r=0.23, color=color)
    assert [round(0.3352 * t) for t in STEPS] == [17, 79, 137, 436]
