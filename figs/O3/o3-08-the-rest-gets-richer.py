"""O3, Chapter 8, fig:kie-rest. How much richer the rest is, against the part that has reacted, for three effects."""

import numpy as np
from _o3_08 import GREY, HEAVY, dot, figure, graph, left_over, page, say
W, H = 5.03, 2.95


@figure("o3-08-the-rest-gets-richer", size=(W, H), aspect="auto", kind="graph",
        alt="Three curves of R over R0 against the part that has reacted. Those for 1.022 and 1.019 rise slowly at first and steeply near the end. At "
            "98 percent they are at 1.088 and 1.076. The curve for 1.001 stays near 1.")
def richer(c):
    page(c, W, H)
    f = graph(c, (1.2, 1.1, 10.6, 6.6), (0, 100), (1.0, 1.12), "part that has reacted, in percent", "$R/R_0$ in the rest", [0, 20, 40, 60, 80, 100],
              [1.0, 1.02, 1.04, 1.06, 1.08, 1.1, 1.12], yd=2)
    for e, ink, dash, dy in ((1.022, HEAVY, "solid", 0.12), (1.019, "accent", "dashed", -0.12), (1.001, GREY, "dash dot", 0.12)):
        last = min(99.2, 100 * (1 - 1.112 ** (1 / (1 / e - 1))))
        c.path([tuple(f(100 * p, left_over(e, p))) for p in [*np.linspace(0, 0.9, 40), *np.linspace(0.905, last / 100, 30)]], color=ink, width=1.4, dash=dash)
        x, y = dot(c, f, 98, left_over(e, 0.98), colour=ink)
        say(c, 10.75, y + dy, f"KIE ${e:.3f}$", ink, "right")
    c.segment(tuple(f(98, 1)), tuple(f(98, 1.12)), color=GREY, width=0.7, dash="dotted")
    say(c, f(98, 0)[0], 6.85, "98 %".replace("%", r"\%"), "mutedtext")
