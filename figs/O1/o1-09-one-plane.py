"""O1, Chapter 9, fig:eli-one-plane. The middle bond of 2-bromo-2,3-dimethylbutane seen from its end, with H opposite to Br and with H beside it."""

from _o1_09 import IN, RIGHT, WRONG, circle, cross, hook, page, words

from chb.figlib import FULL, figure


@figure("o1-09-one-plane", size=(FULL, 2.0), kind="drawing",
        alt="Two Newman circles. In front stand Br at the top and two methyl groups, behind one hydrogen atom and two methyl groups. Left, H points straight down, opposite to Br, "
            "with a green hook. Right, H stands at the upper right, 60 degrees from Br, and H points at no free side; a red cross.")
def one_plane(c):
    page(c, FULL, 2.0)
    for x, angle, say, colour in ((3.0, 180, "180°: the way is open", RIGHT), (9.6, 60, "60°: the way is closed", WRONG)):
        circle(c, (x, 2.85), ("Br", "CH3", "CH3"), ("H", "CH3", "CH3"), angle, r=0.62, reach=1.35)
        words(c, x, 0.35, say, colour)
        (hook if angle == 180 else cross)(c, x + 2.35, 2.85, 0.2)
