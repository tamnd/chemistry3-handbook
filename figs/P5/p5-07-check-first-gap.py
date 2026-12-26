"""P5, Chapter 7, fig:ram-check-gap. The strong lines of two gases, without a scale and without names."""

from _p5 import GREY, STRUT, TURN, page
from _p5_07 import B_N2, B_O2, comb

from chb.figlib import figure

STEP = 1.05                              # one step of each comb on the page, in centimetres


@figure("p5-07-check-first-gap", size=(5.3, 2.0), kind="spectrum",
        alt="Two combs with the same distance between their lines, each beginning at a grey bar for the lamp on the left. In the upper comb the first line stands one and a quarter steps from the lamp, in the lower one three quarters of a step.")
def gap(c):
    page(c, 5.3, 2.0)
    for y, name, b, weights in ((3.0, "A", B_O2, (0, 1)), (0.5, "B", B_N2, (1, 0))):
        c.segment((1.3, y), (13.0, y), width=0.8)
        c.segment((1.3, y), (1.3, y + 1.7), color=GREY, width=4.0)
        c.text((0.6, y + 0.8), STRUT + r"\textbf{" + name + "}")
        for _, x, s in comb(b, *weights):
            at = 1.3 + x / (8 * b) * STEP
            if x > 0 and at < 12.9:
                c.segment((at, y), (at, y + 1.7 * s), color=TURN, width=1.8)
