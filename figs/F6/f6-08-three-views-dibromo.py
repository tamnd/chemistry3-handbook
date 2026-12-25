"""F6, Chapter 8, fig:smo-three-views. Three bottles without a label, three rings, and three numbers that the reader counts."""

from _f6_08 import FULL, GREY, SOURCE, arrow, bottle, canvas, card, ch, figure, pattern, ring, say

PAIRS = ((0, 1), (0, 2), (0, 3))
assert len({pattern(p) for p in PAIRS}) == 3


@figure("f6-08-three-views-dibromo", size=(FULL, 2.45), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: three bottles without a label. (b) What the particles do: three rings of six places with two marks, as neighbours, with one place between them, and opposite each other. "
            "(c) What the symbols say: C6H4Br2 gives C6H3Br3, and how many kinds come out: three empty boxes.")
def views(c):
    canvas(c, FULL, 2.45)
    for k, words in enumerate(("(a) What you see", "(b) What the particles do", "(c) What the symbols say")):
        x0 = 0.05 + 4.52 * k
        card(c, x0, 0.05, x0 + 4.32, 5.5, GREY, 1.0)
        say(c, x0 + 2.16, 5.85, words, size="")
    for k, (level, colour) in enumerate(((0.42, "#7C8794"), (0.5, "#C9A227"), (0.5, "#C9A227"))):
        x = 0.85 + 1.36 * k
        bottle(c, x, 1.3, "?", w=1.15, h=3.0, level=level, colour=colour, k=0.8 if k else 0.7)
    say(c, 2.2, 0.75, "one solid, two liquids")
    x0 = 4.57
    for k, (pair, words) in enumerate(zip(PAIRS, ("neighbours", "one between", "opposite"), strict=True)):
        y = 4.55 - 1.72 * k
        ring(c, x0 + 1.1, y, 0.58, dict.fromkeys(pair, "Br"), disc=0.2)
        say(c, x0 + 2.2, y, words, pos="right")
    x0 = 9.09
    say(c, x0 + 0.35, 4.75, ch("C6H4Br2"), pos="right", color=SOURCE)
    arrow(c, (x0 + 1.85, 4.75), (x0 + 2.4, 4.75), SOURCE)
    say(c, x0 + 2.6, 4.75, ch("C6H3Br3"), pos="right", color=SOURCE)
    say(c, x0 + 0.35, 4.0, ["How many kinds come out", "of each bottle?"], pos="right")
    for k in range(3):
        card(c, x0 + 0.4 + 1.25 * k, 1.35, x0 + 1.4 + 1.25 * k, 2.55, SOURCE, 1.0)
    say(c, x0 + 2.16, 0.75, "your three numbers")
