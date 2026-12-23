"""S2, Chapter 9, fig:drp-drop-on-two-papers. A drop on kitchen paper and a drop on baking paper, from the side."""

from _s2 import CM, WATER, WATER_EDGE, WORD, Art, box, page
from _s2_09 import BAKING, BAKING_LINE, drops_hill

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-drop-on-two-papers", size=(FULL, 1.75), kind="drawing",
        alt="Two sheets of paper from the side, with a drop of water on each. On the left the kitchen paper has a flat wet spot inside, and nothing stands on it. "
            "On the right a round hill of water stands on the baking paper.")
def drop_on_two_papers(c):
    page(c, FULL, 1.75)
    a, h = Art(c), CM * 1.75
    for x0, x1 in ((0.05, 6.55), (6.9, 13.41)):
        a.shape(box(x0, 0.05, x1, h - 0.05, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    a.shape(box(0.6, 1.6, 6.0, 2.05, 0.1), "#FFFFFF", "#5B6472", 1.4)
    a.shape(box(2.0, 1.63, 4.6, 2.02, 0.18), WATER, WATER_EDGE, 1.2)
    for k in range(13):
        a.stroke([(0.85 + 0.4 * k, 1.72), (0.97 + 0.4 * k, 1.93)], "#B9CFE4", 1.2, soft=False)
    a.shape(box(7.45, 1.78, 12.85, 2.05, 0.08), BAKING, BAKING_LINE, 1.4)
    drops_hill(Art(c, (10.15, 2.06)), 1, 0.46)
    a.word((3.3, 0.75), "kitchen paper", WORD)
    a.word((10.15, 0.75), "baking paper", WORD)
