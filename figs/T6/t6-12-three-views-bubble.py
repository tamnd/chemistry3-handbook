"""T6, Chapter 12, opening. A bubble in three views."""

# names
from _t6 import A, GREY, LINE, TANK, mol, page, panel, rect, tint, words
from _t6_12 import SKIN, bubble, film_curve, liquid, star

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-12-three-views-bubble", size=(FULL, H), kind="three-views",
        alt="Three views of a bubble. What you see: round bubbles rise in water. What the molecules do: violet molecules crowd in the bubble on the left, a few are in the film beside the skin, and two have reacted there, drawn as green stars. What the symbols say: the Hatta number is the thickness of the film times the root of k over D, over a small graph of a sagging curve.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    liquid(c, 0.4, 1.6, 4.1, 6.6)
    for x, y, r in ((1.2, 2.3, 0.3), (2.9, 2.9, 0.34), (1.7, 3.9, 0.3), (3.3, 4.6, 0.28), (1.1, 5.4, 0.33), (2.5, 5.7, 0.3)):
        bubble(c, x, y, r)
    c.arrow((2.25, 4.4), (2.25, 5.15), color=TANK, width=1.5)
    words(c, 2.25, 0.85, ["Bubbles rise,", "and most of the gas leaves."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    liquid(c, 6.1, 1.6, 8.7, 6.6)
    rect(c, 6.1, 1.6, 7.4, 6.6, colour=None, width=0, fill=tint(TANK, 0.76))
    c.path([(6.1, 1.6), (6.1, 6.6)], color=SKIN, width=2.0)
    c.segment((7.4, 1.6), (7.4, 6.6), color=GREY, width=0.9, dash="dashed")
    for x, y in ((4.95, 5.75), (5.6, 5.5), (4.9, 5.1), (5.7, 4.8), (5.2, 4.3), (4.9, 3.6), (5.6, 3.3), (5.1, 2.7), (5.7, 2.2), (4.95, 1.95)):
        mol(c, x, y, "A", 0.13)
    for x, y in ((6.4, 5.3), (6.35, 2.6), (6.75, 3.9)):
        mol(c, x, y, "A", 0.13)
    for x, y in ((6.6, 4.6), (6.95, 2.3), (7.1, 5.5)):
        star(c, x, y, 0.18)
    words(c, 5.2, 6.35, "gas", colour="mutedtext")
    words(c, 6.75, 6.35, "film", colour="mutedtext")
    words(c, 8.05, 6.35, "bulk", colour="mutedtext")
    words(c, 6.75, 0.85, ["A layer of still water:", "some react on the way."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    words(c, 11.2, 5.9, r"$\mathrm{Ha} = \delta\,\sqrt{\frac{k}{D}}$")
    c.path([(9.9, 4.9), (9.9, 2.3), (12.7, 2.3)], color=LINE, width=1.1)
    c.path([(9.9 + 2.4 * i / 40, 2.3 + 2.1 * film_curve(i / 40, 3.0)) for i in range(41)], color=A, width=2.0)
    c.segment((12.3, 2.3), (12.3, 4.7), color=GREY, width=0.9, dash="dashed")
    words(c, 9.7, 4.4, r"$c_\mathrm{s}$", pos="left", gap=0)
    words(c, 12.3, 2.0, r"$\delta$")
    words(c, 11.2, 0.85, ["One number says", "where they react."])
