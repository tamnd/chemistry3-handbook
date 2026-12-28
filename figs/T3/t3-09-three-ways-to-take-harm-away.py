"""T3, Chapter 9, fig:dlt-three-ways-to-take-harm-away. Three moves that close a gate inside the molecule's shape: grow it too
large to pass (uptake), make it love water so it leaves (uptake), take away the part that fits (act). A drawing, no real group."""

import math

from _t3 import page, words
from _t3_09 import ASK, CHAIN, SMALL, bead, chain
from chb.figlib import figure

WET = "#3EA7C4"   # water, a cyan kept clear of the molecule's blue (SMALL)


@figure("t3-09-three-ways-to-take-harm-away", size=(5.3, 2.8), kind="drawing",
        alt="Three panels in a row, each a way to close a gate. Left: a small dot grown into a long chain, too wide for a gate, "
            "labelled make it too large. Middle: a dot given a water-loving tag so it leaves the body, labelled make it leave. "
            "Right: a dot whose small fitting shape is struck through, labelled take the fitting part away. A drawing.")
def three(c):
    page(c, 5.3, 2.8)
    heads = ["make it too large", "make it leave", "take the part away"]
    gates = ["gate: uptake (size)", "gate: uptake (ratio)", "gate: act"]
    xs = [2.3, 6.7, 11.1]
    for x, h, g in zip(xs, heads, gates):
        words(c, x, 6.2, h, colour="ink")
        words(c, x, 0.7, g, colour=ASK, size="small")

    # left: grown into a chain
    chain(c, xs[0] - 0.6, 3.4, n=5, r=0.12, step=0.26, colour=CHAIN, angle=0.0)
    words(c, xs[0], 2.4, "too wide to pass", colour="ink", size="small")

    # middle: a dot with a water-loving tag, an arrow leaving
    bead(c, xs[1] - 0.2, 3.6, r=0.16, colour=SMALL)
    c.circle((xs[1] + 0.25, 3.6), 0.16, fill=WET, color=WET, width=1.0)
    c.segment((xs[1] - 0.06, 3.6), (xs[1] + 0.09, 3.6), color="ink", width=0.9)
    for i in range(3):
        a = math.radians(-20)
        c.segment((xs[1] + 0.5 + i * 0.3, 3.6 + 0.3), (xs[1] + 0.5 + i * 0.3 + 0.2 * math.cos(a), 3.6 + 0.3 + 0.2 * math.sin(a)),
                  color=WET, width=1.0)
    words(c, xs[1], 2.4, ["loves water,", "so it leaves"], colour="ink", size="small")

    # right: a dot with its fitting notch struck out
    bead(c, xs[2], 3.6, r=0.3, colour=SMALL)
    c.segment((xs[2] + 0.3, 3.75), (xs[2] + 0.6, 3.9), color="ink", width=1.2)
    c.segment((xs[2] + 0.3, 3.45), (xs[2] + 0.6, 3.3), color="ink", width=1.2)
    c.segment((xs[2] + 0.28, 4.1), (xs[2] + 0.62, 3.1), color=ASK, width=1.6)
    words(c, xs[2], 2.4, ["no part left", "that fits"], colour="ink", size="small")
