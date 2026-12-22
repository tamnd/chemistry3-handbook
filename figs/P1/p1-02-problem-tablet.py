"""P1, Chapter 2, fig:mol-problem-tablet. A glass of water and a tablet on a scale, before and after the fizz."""

from _p1_02 import scale, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

BEFORE, AFTER = 254.35, 253.91
assert f"{BEFORE - AFTER:.2f}" == "0.44"


@figure("p1-02-problem-tablet", size=(FULL, 1.9), panels=2, kind="drawing",
        alt="Two pictures of a kitchen scale. Before: a glass of water and a white tablet beside it, both on the scale, "
            "254.35 g. After: the glass, in which the tablet has dissolved, and no tablet, 253.91 g.")
def tablet(before, after):
    for c, mass in ((before, BEFORE), (after, AFTER)):
        c.view(-3.4, 3.4, -0.1, 4.0)
        top = scale(c, 0, 0, f"{mass:.2f} g", w=4.6)
        x = -0.7
        c.polygon([(x - 0.78, top + 0.08), (x + 0.78, top + 0.08), (x + 0.9, top + 1.9), (x - 0.9, top + 1.9)], color=None,
                  fill=tint("accent", 0.85))
        c.segment((x - 0.9, top + 1.9), (x + 0.9, top + 1.9), color="accent", width=0.8)
        c.path([(x - 1.0, top + 2.5), (x - 0.78, top + 0.04), (x + 0.78, top + 0.04), (x + 1.0, top + 2.5)], width=1.3)
        if c is before:
            c.rounded_rect(0.75, top + 0.03, 1.85, top + 0.38, 0.08, width=0.8, fill="white")
