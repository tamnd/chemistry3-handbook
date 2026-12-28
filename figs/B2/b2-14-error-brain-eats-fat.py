"""B2, Chapter 14, error brain eats fat."""

from _b2_14 import BRAIN, CARBON, FAT_INK, LIVER_INK, WRONG, cross, hook, icon, page, panel, words

from chb.figlib import FULL, figure

H = 2.4


@figure("b2-14-error-brain-eats-fat", size=(FULL, H), kind="story",
        alt="Fat tissue at the left. A dashed way for long fatty acids runs to the brain at the right and ends at a red cross. A second way runs down to the liver, and from there small ketone bodies reach the brain.")
def f(c):
    page(c, FULL, H)
    for x, y, w, t, ink in ((1.7, 4.6, 2.8, "fat tissue", FAT_INK), (6.7, 1.3, 2.8, "liver", LIVER_INK), (11.8, 4.6, 2.6, "brain", BRAIN)):
        panel(c, x - w / 2, y - 0.75, x + w / 2, y + 0.75, ink, k=0.88, width=1.2)
        words(c, x, y, t, ink)
    c.arrow((3.3, 4.75), (9.9, 4.75), color=WRONG, width=1.6, dash="dashed")
    cross(c, 10.2, 4.75, 0.26, width=2.4)
    icon(c, "fatty", 5.2, 5.2)
    words(c, 5.65, 5.2, "long fatty acids", pos="right")
    c.arrow((2.2, 3.7), (5.1, 1.4), color=CARBON, width=2.0)
    icon(c, "fatty", 1.0, 2.3)
    words(c, 1.45, 2.3, "fatty acids", pos="right")
    c.arrow((8.3, 1.4), (11.3, 3.7), color=CARBON, width=2.0)
    icon(c, "ketone", 10.35, 2.3)
    words(c, 10.85, 2.3, "ketone bodies", pos="right")
    hook(c, 10.6, 1.6, 0.24)
