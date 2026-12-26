"""O3, Chapter 12: line that bends at the limit."""

from _o3_12 import bend
from _o3_12_draw import FULL, page, ACID, axes, computed, GREY, lines, model, np, words, figure


@figure("o3-12-line-that-bends-at-the-limit", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Logarithm of the rate constant against pKa. On the right the points fall on a line of slope 0.7. Toward strong "
            "acids the curve bends into a flat line at lg k equal to 10, the speed of meeting.")
def line_that_bends_at_the_limit(c):
    page(c, FULL, 2.75)
    at = axes(c, (1.6, 9.6, 1.1, 6.2), (-10, 10), (2, 12), [-10, -5, 0, 5, 10], [2, 4, 6, 8, 10, 12], "p$K_\\mathrm{a}$ of the acid", "$\\lg k_\\mathrm{HA}$", ["$-$10", "$-$5", "0", "5", "10"])
    x = np.linspace(-10, 10, 201)
    c.path([at(-10, 10), at(10, 10)], color=GREY, width=1.0, dash="dashed")
    c.path([at(u, 9 - 0.7 * u) for u in (-4.2, 10)], color=GREY, width=1.0, dash="dashed")
    c.path([at(u, v) for u, v in zip(x, bend(x))], color=ACID, width=2.0, layer=3)
    for u in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9):
        computed(c, *at(u, float(bend(u))), ACID, 0.085)
    words(c, *at(5.2, 10.5), "the speed of meeting", "mutedtext")
    words(c, *at(5.4, 6.6), "slope 0.7", ACID)
    words(c, *at(-6.8, 9.0), "slope 0", ACID)
    lines(c, 10.1, 5.2, ["Right: the proton", "decides."], pos="right")
    lines(c, 10.1, 3.6, ["Left: each meeting", "is a success, and", "the meeting decides."], pos="right")
    model(c, 13.4, 6.6)
