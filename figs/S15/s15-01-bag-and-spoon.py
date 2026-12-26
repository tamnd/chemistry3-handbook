"""S15, Chapter 1, fig:gra-bag-and-spoon. The opening question: a bag of rice, 100 counted grains, and a scale."""

from _s15 import GREY, MARK, bag, page, pocket_scale
from _s15_01 import RICE, heap

from chb.figlib import FULL, figure


@figure("s15-01-bag-and-spoon", size=(FULL, 1.95), kind="drawing",
        alt="On the left a tied bag of rice with the words 1 kg and a question mark. In the middle a small heap of grains with the words 100 grains, counted. "
            "On the right the same heap on a pocket scale that shows 2.0 g.")
def opening(c):
    page(c, FULL, 1.95)
    c.path([(0.2, 0.55), (13.2, 0.55)], color=GREY, width=1.0)
    bag(c, 2.2, 0.55, 3.0, 3.3, RICE)
    c.text((2.2, 1.75), "rice, 1 kg")
    c.text((2.2, 1.2), "how many grains?", color=MARK)
    heap(c, 6.8, 0.57, 100, 2.6, seed=3, high=0.75)
    c.text((6.8, 2.0), "100 grains")
    c.text((6.8, 1.55), "somebody counted them", color="mutedtext", size="footnotesize")
    top = pocket_scale(c, 11.2, 0.55, "2.0 g", 3.2)
    heap(c, 11.2, top, 100, 2.4, seed=3, high=0.75)
    c.text((11.2, 2.75), "the same 100")
