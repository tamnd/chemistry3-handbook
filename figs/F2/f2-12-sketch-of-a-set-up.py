"""F2, Chapter 12, fig:nbk-sketch. A sketch with five words, and the paragraph that says the same."""

from _f2_12 import INK, WATER, hand, page

from chb.figlib import FULL, figure, tint

HIGH = 5.2
TEXT = ["I put a plastic funnel into a cup, so that its", "tube did not reach the liquid. In the funnel", "lay a folded coffee filter. Its edge was a", "little lower than the edge of the funnel.",
        "The sand lay in the filter, and the water", "stood over the sand, but lower than the", "edge of the paper, so that nothing ran", "down between the paper and the funnel."]


@figure("f2-12-sketch-of-a-set-up", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="On the left a sketch by hand of a funnel with a filter in a cup, with five words: funnel, paper, water, sand, cup. The water stands lower than the edge of the paper, and the tube of the "
            "funnel ends above the liquid in the cup. On the right a paragraph of eight lines that says the same in words.")
def sketch(c):
    c.view(0, 13.46, 0, HIGH)
    page(c, 0.1, 0.1, 5.9, HIGH - 0.05, step=99)
    x = 2.5
    # the liquids and the sand first, then the lines of the pen
    c.polygon([(x - 1.02, 4.0), (x + 1.02, 4.0), (x + 0.12, 2.72), (x - 0.12, 2.72)], fill=tint(WATER, 0.7), color=None)
    c.polygon([(x - 0.5, 3.27), (x + 0.52, 3.31), (x + 0.12, 2.72), (x - 0.12, 2.72)], fill="#D9BE86", color=None)
    c.polygon([(x - 0.92, 0.5), (x + 0.92, 0.5), (x + 0.98, 1.2), (x - 0.98, 1.2)], fill=tint(WATER, 0.7), color=None)
    c.path([(x - 1.45, 4.62), (x - 0.17, 2.75), (x - 0.15, 1.75)], color=INK, width=1.3)
    c.path([(x + 1.45, 4.6), (x + 0.17, 2.75), (x + 0.15, 1.62)], color=INK, width=1.3)
    c.path([(x - 1.2, 4.34), (x, 2.6), (x + 1.2, 4.36)], color=INK, width=0.9, dash="dashed")
    c.path([(x - 1.12, 2.45), (x - 0.92, 0.47), (x + 0.92, 0.5), (x + 1.13, 2.47)], color=INK, width=1.3)
    c.path([(x - 1.02, 4.0), (x + 1.02, 4.02)], color=INK, width=0.8)
    c.path([(x - 0.98, 1.2), (x + 0.98, 1.22)], color=INK, width=0.8)
    for word, y, at in (("funnel", 4.75, (x + 1.4, 4.55)), ("paper", 4.2, (x + 1.1, 4.22)), ("water", 3.65, (x + 0.7, 3.75)), ("sand", 3.1, (x + 0.35, 3.1)), ("cup", 1.9, (x + 1.08, 1.9))):
        c.segment(at, (4.45, y), color=INK, width=0.6)
        hand(c, 4.55, y, word, size="small")
    line = page(c, 6.3, 0.1, 13.3, HIGH - 0.05, step=0.55, first=0.55)
    for i, s in enumerate(TEXT):
        hand(c, 6.55, line(i), s)
