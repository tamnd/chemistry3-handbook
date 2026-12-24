"""F6, Chapter 1, fig:fcm-look-first. Whole grains of starch, and grains with a hole or a channel."""

from _f6_01 import FULL, GREY, SOURCE, W, figure, grain, page, random, say


@figure("f6-01-look-here-first", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two round fields as in a microscope. In the left one ten whole grains of starch with soft rings. In the right one ten grains, of which four have "
            "a dark hole or a channel to the edge. An arrow points to one with a channel.")
def look(c):
    page(c, FULL, 2.5)
    places = [(-1.35, 1.0), (0.0, 1.45), (1.35, 1.0), (-1.75, -0.2), (-0.55, 0.3), (0.7, 0.15), (1.8, -0.25), (-1.05, -1.3), (0.2, -1.05), (1.25, -1.35)]
    for x, eaten in ((3.4, {}), (10.0, {1: 1, 4: 2, 6: 1, 8: 2})):
        c.circle((x, 3.35), 2.75, color=GREY, width=1.2, fill="#FBFAF6")
        rnd = random.Random(7 if eaten else 3)
        for k, (u, v) in enumerate(places):
            grain(c, x + u, 3.4 + v, 0.42 + 0.16 * rnd.random(), eaten.get(k, 0), seed=k + 20 * bool(eaten))
        say(c, x, 0.25, "some of them eaten" if eaten else "all of them whole")
    c.path([(6.7, 5.3), (6.75, 4.1), (8.86, 3.72)], color=SOURCE, width=1.8, arrow="->")
    say(c, 6.7, 5.98, ["who ate", "here?"], color=SOURCE)
