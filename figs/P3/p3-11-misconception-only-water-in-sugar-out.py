"""P3, Chapter 11, fig:osm-only-water. A wall that lets only water pass and a wall that lets both pass, each at the end."""

from _p3_11 import SUGAR, WATER, page, places, sugar, tube, words

from chb.figlib import FULL, figure

HALF = ("#F0F0F0", "#F0F0F0")


@figure("p3-11-misconception-only-water-in-sugar-out", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="Two U-shaped tubes at the end of the experiment. On the left the wall lets only water pass: all sugar is in the right arm and the right level is higher. On the right the wall lets both pass: there is as much sugar in the left arm as in the right one and the levels are equal.")
def two(c):
    page(c, FULL, 3.0)
    for x, left, right, name, say in ((3.3, 2.2, 4.0, "only water passes", "one side rises"), (10.0, 3.1, 3.1, "water and sugar pass", "both sides are the same")):
        same = left == right
        kw = {"fills": ("#F9E4EA", "#F9E4EA"), "colours": (SUGAR, SUGAR)} if same else {}
        tube(c, x, 1.0, 1.0, left, right, 4.9, half=1.35, bore=1.0, pores=3 if same else 6, **kw)
        arms = [(1, 4), (-1, 4)] if same else [(1, 8)]
        for d, n in arms:
            u0, u1 = sorted((x + d * 1.12, x + d * 1.58))
            for i, (u, v) in enumerate(places(n, (u0, 2.6, u1, 1.0 + right - 0.22), 0.3, seed=81 + n)):
                sugar(c, u, v, 0.1, 50 * i)
            for i, (a, b) in enumerate(((0.45, 1.42), (1.0, 1.85))[: 2]):
                sugar(c, x + d * a, b, 0.1, 60 * i + 10)
        words(c, x, 6.9, name)
        words(c, x, 6.4, "at the end", "mutedtext", size="footnotesize")
        words(c, x, 0.45, say, SUGAR if same else WATER)
    assert HALF
