"""P6, Chapter 10, fig:vir-check-order. Hole and hill of one gas at three temperatures without their numbers."""

from _p6_10 import FULL, graph, hole_and_hill, page, smooth, words

from chb.figlib import figure


@figure("p6-10-check-order-the-areas", size=(FULL, 2.5), kind="graph",
        alt="Three graphs A, B and C with the same scale. In A the hill is somewhat larger than the hole. In B the hill is "
            "low and the hole larger. In C the hill is high and by far the largest.")
def fig(c):
    page(c, FULL, 2.5)
    for i, t in enumerate((240, 900, 130)):
        x = 0.7 + 4.3 * i
        f = graph(c, (x, 1.0, x + 3.6, 5.1), (0, 0.9), (-0.12, 0.25), (), (), "distance", "")
        hole_and_hill(c, f, t, 0.9, width=1.6, step=0.12)
        words(c, x + 2.6, 5.3, "ABC"[i])
    assert smooth(130) < smooth(240) < 0 < smooth(900)
