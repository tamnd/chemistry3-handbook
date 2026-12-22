"""F3, Chapter 13, fig:con-width-from-gaps. The width of the ball from three distances that light can measure."""

from _f3_13 import FIXED, OTHER, READ, shiny, tint

from chb.figlib import FULL, figure


@figure("f3-13-width-from-gaps", size=(FULL, 2.2), kind="apparatus",
        alt="A ball between two glass plates that stand upright. Above, a long arrow L goes from plate to plate. Below, two short arrows: d1 "
            "for the gap on the left and d2 for the gap on the right. The width D of the ball is L minus d1 minus d2.")
def width_from_gaps(c):
    r, y, left, right = 1.6, 2.2, 2.3, 7.7
    x = 4.95
    for a, b in ((left - 0.7, left), (right, right + 0.7)):
        c.polygon([(a, 0.2), (b, 0.2), (b, 4.2), (a, 4.2)], fill=tint("#CFE0EC", 0.2), color=READ, width=0.8)
    shiny(c, x, y, r)
    c.path([(x - r, y), (x - r, 0.2)], color="muted", width=0.5, dash="dashed")
    c.path([(x + r, y), (x + r, 0.2)], color="muted", width=0.5, dash="dashed")

    def both(a, b, h, words, colour, above=True):
        c.arrow(((a + b) / 2, h), (a, h), color=colour, width=0.9)
        c.arrow(((a + b) / 2, h), (b, h), color=colour, width=0.9)
        c.label(((a + b) / 2, h + (0.32 if above else -0.36)), words, pos="center", color=colour)

    both(left, right, 4.45, "L", OTHER)
    both(left, x - r, 0.45, "d_1", FIXED)
    both(x + r, right, 0.45, "d_2", FIXED)
    c.text((left - 0.35, -0.2), "glass", pos="center")
    c.text((right + 0.35, -0.2), "glass", pos="center")
    c.label((9.0, 3.0), r"D = L - d_1 - d_2", pos="right", gap=0)
    c.text((9.0, 1.9), "Only light meets the sides.", pos="right", gap=0)
    c.view(0, 13.3, -0.45, 5.0)
