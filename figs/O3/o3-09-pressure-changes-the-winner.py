"""O3, Chapter 9, fig:cuh-pressure-changes-the-winner. The ratio R to S against the pressure of hydrogen in the model."""

from _o3_09 import A_INK, B_INK, R, both, computed, graph, math, model, page, ratio, say

from chb.figlib import FULL, figure

def pressure(h, form=10.0, leave_=1000.0, slow=0.10, fast=10.0):
    """R to S when X forms `form` times as often as Y, both let go with leave_ per second, and the exits grow with the pressure h."""
    return (fast * h / (leave_ + fast * h)) / (form * slow * h / (leave_ + slow * h))


assert [round(pressure(h), 2) for h in (1, 10, 100, 1000, 3000)] == [9.90, 9.10, 5.05, 1.00, 0.42]


@figure("o3-09-pressure-changes-the-winner", size=(FULL, 2.75), kind="graph",
        alt="A graph on powers of ten. The ratio R to S against the pressure of hydrogen from 1 to 10,000 times the lowest one. It starts "
            "at 9.9, is 9.1 at 10, 5.1 at 100 and 1.0 at 1000, and goes down to 0.2 at 10,000. Above the line at 1 there is more R, below "
            "it more S.")
def views(c):
    page(c, FULL, 2.75)
    f = graph(c, (1.6, 1.35, 9.6, 5.8), (0, 4), (-0.85, 1.2), "pressure of hydrogen, lowest = 1", "ratio R : S", range(5), (-0.69897, 0, 0.69897, 1), ["1", "10", "100", "1000", r"10{,}000"],
              ["0.2", "1", "5", "10"])
    f.curve(lambda h: math.log10(pressure(10 ** h)), 0, 4, color="accent", width=1.8)
    c.segment(tuple(f(0, 0)), tuple(f(4, 0)), color="ink", width=1.0, dash="dashed")
    for h, words in ((1, "9.9"), (10, "9.1"), (100, "5.05"), (1000, "1.0")):
        p = f(math.log10(h), math.log10(pressure(h)))
        computed(c, *p, r=0.09)
        say(c, p[0] + 0.15, p[1] - 0.28 if h < 100 else p[1] + 0.25, words, pos="right")
    say(c, 9.9, f(0, 0.5)[1], "more R, from Y", pos="right", color=B_INK)
    say(c, 9.9, f(0, -0.35)[1], "more S, from X", pos="right", color=A_INK)
    say(c, 9.9, f(0, 1.0)[1], "door wide", pos="right", color="mutedtext")
    say(c, 9.9, f(0, -0.75)[1], "door narrow", pos="right", color="mutedtext")
    model(c, 13.3, 0.25)
