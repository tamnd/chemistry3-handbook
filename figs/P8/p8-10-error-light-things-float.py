"""P8, Chapter 10, fig:stl-error-light. Both fall."""

from _p8_10 import RED, STRUT, WATER, arrow, fall, grain, page, vessel, words

from chb.figlib import figure


@figure("p8-10-error-light-things-float", size=(5.3, 2.8), kind="drawing",
     alt="A tall glass of water with a large and a small grain. Both began at one dashed line near the top. A long arrow leads down to the large grain, and a short one to the small grain. Beside them stands: the same density, 2.65 g/cm³.")
def error_light_things_float(c):
    page(c, 5.3, 2.8)
    vessel(c, 1.6, 0.7, 5.6, 5.8, 5.3, WATER, 0.86)
    c.segment((1.7, 5.4), (7.1, 5.4), color="muted", width=1.0, dash="dashed")
    c.text((7.4, 5.4), STRUT + "start of both", pos="right", color="mutedtext", gap=0)
    c.path([(3.1, 5.4), (3.1, 1.95)], color=RED, width=2.0, arrow="->")
    grain(c, 3.1, 1.45, 0.42, light=0.5, width=1.1)
    c.path([(5.7, 5.4), (5.7, 4.65)], color=RED, width=2.0, arrow="->")
    grain(c, 5.7, 4.45, 0.16, light=0.5, width=1.0)
    words(c, 10.2, 3.5, ["one stuff, one density:", "2.65 g/cm³"])
    words(c, 10.2, 2.1, ["Both fall.", "The small one is slow."])
