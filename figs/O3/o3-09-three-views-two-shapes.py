"""O3, Chapter 9, fig:cuh-three-views-two-shapes. One clear liquid, a crowd of two shapes, and one line with two passes."""

from _o3_09 import GREY, both, flask, hills, level, model, page, say, shape, two

from chb.figlib import FULL, figure


@figure("o3-09-three-views-two-shapes", size=(FULL, 2.6), kind="three-views",
        alt="Three frames. What you see: a flask with one clear liquid. What the molecules do: nine stretched molecules A and one folded "
            "molecule B, which turn into each other. What the symbols say: two valleys A and B with a low hill between them, a pass on "
            "each side, and one arrow between the heights of the two tops.")
def views(c):
    page(c, FULL, 2.6)
    (a, _, w, h), (b, _, _, _), (d, _, _, _) = two(c, 0.1, 0.65, 13.2, 5.0, ["what you see", "what the molecules do", "what the symbols say"], between=0.35)
    flask(c, a + w / 2, 1.5, 3.1)
    say(c, a + w / 2, 1.05, "one clear liquid")
    spots = ((0.75, 4.3, 10), (2.1, 4.75, -30), (3.45, 4.35, 60), (0.7, 3.1, 80), (3.5, 2.9, -20), (0.8, 1.85, -35), (2.05, 1.35, 15), (3.35, 1.6, 40),
             (1.9, 3.65, 20))
    for x, y, t in spots:
        shape(c, b + x, y + 0.1, "A", 0.3, turn=t)
    shape(c, b + 2.15, 2.55, "B", 0.3)
    c.arrow((b + 1.95, 3.35), (b + 2.1, 2.95), color=GREY, width=0.9, both=True)
    f = hills(c, (d + 0.3, 1.75, d + w - 0.3, 4.75), 0, 12, 38, 80, 62, -35, 88, width=1.3)
    top, low_ = f(2, 80), f(8.4, 62)
    level(c, tuple(top), (f(5.6, 0)[0], top[1]))
    level(c, tuple(low_), (f(4.8, 0)[0], low_[1]))
    c.arrow((f(5.2, 0)[0], top[1]), (f(5.2, 0)[0], low_[1]), color="accent", width=1.4, both=True)
    say(c, d + w / 2, 1.05, "one arrow decides")
    model(c, 13.3, 0.25)
