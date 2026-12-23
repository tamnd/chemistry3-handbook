"""S14, Chapter 3, fig:brg-problem-late-layers. Hands of clocks for the waves of ten layers, each 1.1 waves later."""

from _s14_03 import RAY, STRUT, along, page

from chb.figlib import FULL, figure


@figure("s14-03-problem-late-layers", size=(FULL, 1.25), kind="graph",
        alt="A row of ten round clocks for the layers 1 to 10, each with one hand. The hand of layer 1 points straight up. From each clock to the next the hand is a tenth of a turn farther, clockwise.")
def late_layers(c):
    page(c, FULL, 1.25)
    for k in range(10):
        x, y = 1.0 + 1.27 * k, 1.95
        c.circle((x, y), 0.55, color="muted", width=1.0, fill="white")
        for t in range(10):
            c.segment(along((x, y), 36 * t + 90, 0.55), along((x, y), 36 * t + 90, 0.47), color="muted", width=0.6)
        c.arrow((x, y), along((x, y), 90 - 360 * 1.1 * k, 0.46), color=RAY, width=1.8)
        c.circle((x, y), 0.05, color=RAY, fill=RAY)
        c.text((x, 1.05), STRUT + str(k + 1))
    c.text((6.73, 0.4), STRUT + "layer, counted from the top")
