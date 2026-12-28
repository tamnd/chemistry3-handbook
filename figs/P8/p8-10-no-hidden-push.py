"""P8, Chapter 10, fig:stl-no-push. What acts on a grain that hovers, and what does not."""

from _p8_10 import BACK, RED, STRUT, WATER, arrow, cross, crowd, grain, hook, page, spread, tint, words

from chb.figlib import figure


@figure("p8-10-no-hidden-push", size=(5.3, 2.8), kind="drawing",
     alt="A grain hovers in water. A long arrow down is its weight, and a shorter arrow up is the lift. Two dashed arrows that point up are crossed out: a push of the crowd below, and a wish to spread.")
def no_hidden_push(c):
    page(c, 5.3, 2.8)
    c.polygon([(0.4, 0.4), (13.0, 0.4), (13.0, 6.7), (0.4, 6.7)], fill=tint(WATER, 0.9), color=None, width=0, layer=BACK)
    grain(c, 4.2, 3.7, 0.5, light=0.6, width=1.1)
    arrow(c, (4.2, 3.7), (4.2, 1.1), RED, 2.4)
    arrow(c, (4.2, 4.2), (4.2, 5.2), WATER, 2.4)
    c.text((3.95, 1.7), STRUT + "weight", pos="left", color=RED, gap=0)
    c.text((3.95, 4.9), STRUT + "lift", pos="left", color=WATER, gap=0)
    hook(c, 1.5, 1.7)
    hook(c, 1.5, 4.9)
    for x, n in ((7.6, ["a push of the", "crowd below"]), (10.9, ["a wish", "to spread"])):
        grain(c, x, 3.0, 0.3, light=0.75)
        c.path([(x, 3.35), (x, 5.0)], color="muted", width=2.2, dash="dashed", arrow="->")
        cross(c, x, 4.15, 0.3)
        words(c, x, 1.9, n)
    words(c, 9.25, 6.0, "drawn by many, found by nobody")
    words(c, 3.2, 6.0, "at work")
