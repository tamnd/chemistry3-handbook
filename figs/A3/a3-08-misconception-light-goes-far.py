"""A3, Chapter 8, fig:ppr-wrong-light. A small guest that is held and a large one that is not."""

from _a3_08 import FIRST, SECOND, THIRD, WATER, field, oval, page, tint, words

from chb.figlib import FULL, figure

H = 2.7


@figure("a3-08-misconception-light-goes-far", size=(FULL, H), kind="particles",
        alt="A fibre with OH groups at the bottom. A small blue molecule with three OH groups is bound to it by three dashed bonds and is far behind. A large ochre"
            " molecule without polar groups floats far ahead with an arrow.")
def wrong(c):
    page(c, FULL, H)
    wood = "#8B7355"
    field(c, 0.3, 1.5, 13.1, 5.5, tint(WATER, 0.9))
    c.rounded_rect(0.3, 0.85, 13.1, 1.5, 0.15, color=wood, width=1.0, fill=tint(wood, 0.6))
    for k in range(13):
        x = 0.8 + k
        c.segment((x, 1.5), (x, 1.85), color=THIRD, width=1.3)
        c.circle((x, 1.92), 0.08, fill=THIRD, color=THIRD, width=0.4)
    for s in (-1, 0, 1):
        c.segment((2.8 + s, 2.0), (2.8 + 0.42 * s, 2.75), color=THIRD, width=1.3, dash="densely dashed")
        c.circle((2.8 + 0.42 * s, 2.82), 0.09, fill=THIRD, color=THIRD, width=0.4)
    c.circle((2.8, 3.15), 0.42, fill=FIRST, color=FIRST, width=1.0)
    oval(c, 9.0, 3.7, 1.45, 0.8, SECOND, 0.7)
    c.arrow((10.5, 3.7), (12.3, 3.7), color=WATER, width=1.8)
    words(c, 2.8, 4.05, "small, and held", FIRST)
    words(c, 9.0, 4.95, "large, and on its way", SECOND)
    c.arrow((0.8, 5.95), (12.6, 5.95), color=WATER, width=1.2)
    words(c, 6.7, 6.35, "the way of the water", WATER)
    words(c, 6.7, 0.45, "fibre with OH groups", wood)
