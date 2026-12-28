"""Q2, Chapter 9, fig:spr-small-box. How many balls would lie at a wall if the box had no copies."""

from _q2_09 import FIELD, FULL, GREY, SIDE, SMALL, graph, page, rect, words

from chb.figlib import figure


@figure("q2-09-small-box-small-truth", size=(FULL, 2.7), kind="drawing",
        alt="Left: a square box with a tinted border as thick as the distance of two neighbours. Most of its area is border. Right: bars for the share of the "
            "balls that lie at a wall: 82 percent of 108 balls, 50 of a thousand, 26 of ten thousand, 6 of a million.")
def fig(c):
    page(c, FULL, 2.7)
    d = 0.37
    share = [100 * (1 - (1 - 2 * d / (n / 21.25) ** (1 / 3)) ** 3) for n in (108, 1000, 10000, 1000000)]
    assert [round(s) for s in share] == [82, 50, 26, 6], share
    k = 4.0 / SIDE
    rect(c, 0.9, 1.5, 4.9, 5.5, width=1.6, color="ink", fill=FIELD, k=0.7)
    rect(c, 0.9 + d * k, 1.5 + d * k, 4.9 - d * k, 5.5 - d * k, color=GREY, width=0.7, fill="#FFFFFF", k=0.0)
    words(c, 2.9, 3.5, "inside")
    words(c, 2.9, 1.93, "at a wall", size=SMALL)
    words(c, 2.9, 0.75, "108 balls, side 1.72 nm")
    f = graph(c, (7.2, 1.5, 13.2, 5.4), (0, 4), (0, 100), (), (0, 50, 100), "number of balls", "share at a wall / \\%")
    for i, (s, name) in enumerate(zip(share, ("108", "1000", "10,000", "a million"))):
        rect(c, *f(i + 0.2, 0), *f(i + 0.8, s), color=FIELD, fill=FIELD, k=0.6)
        words(c, *f(i + 0.5, s + 6), f"{s:.0f}")
        words(c, f(i + 0.5, 0)[0], 1.2, name, size=SMALL)
