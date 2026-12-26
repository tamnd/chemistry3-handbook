"""T1, Chapter 10, summary. A box with its two arrows and the four questions of the chapter."""

from _t1_10 import FULL, GREY, IN, MARK, OUT, WATER, arrow, curve, dot, dotted_box, figure, math, page, panel, plot, poly, tank, words

H = 3.55


@figure("t1-10-summary-in-time", size=(FULL, H), kind="drawing",
        alt="Above: a tank with a dotted line round it, an arrow in and an arrow out, and the sentence stored is in minus out. Below four small graphs with four questions. How fast? The slope of the content is in minus out. Highest when? Where the two flows cross. Where does it rest? Where in and out cross against the content. When is it there? After three mean times, content over flow.")
def way(c):
    page(c, FULL, H)
    tank(c, 5.4, 6.0, 7.9, 8.1, 1.2)
    dotted_box(c, 5.0, 5.65, 8.3, 8.45)
    arrow(c, [(3.0, 7.7), (5.35, 7.7)], "mass")
    arrow(c, [(7.95, 6.3), (10.2, 6.3)], "gone")
    c.path([(6.65, 6.9), (6.65, 7.75)], color=WATER, width=2.2, arrow="->", layer=MARK)
    words(c, 2.9, 7.7, "in", pos="left", colour=IN)
    words(c, 10.35, 6.3, "out", pos="right", colour=OUT)
    words(c, 10.9, 7.7, ["stored is", "in minus out"], colour=WATER)
    cards = (("How fast?", ["the slope is", "in minus out"]), ("Highest when?", ["where the", "flows cross"]), ("Where does it rest?", ["where in", "meets out"]), ("When is it there?", ["after three", "mean times"]))
    for k, (ask, says) in enumerate(cards):
        x0 = 0.1 + 3.35 * k
        panel(c, x0, 0.1, x0 + 3.2, 5.35, ask)
        at = plot(c, (x0 + 0.45, 1.8, x0 + 2.7, 4.2), (0, 10), (0, 10), (), (), "content" if k == 2 else "time", "", drop=0.3)
        words(c, x0 + 1.6, 0.72, says, colour=GREY)
        if k == 0:
            curve(c, at, lambda t: 1 + 0.08 * t * t, 0, 9.8, WATER)
            poly(c, at, [(3, 1), (9.5, 1 + 2.88 + 0.96 * 3.5)], GREY, width=1.0)          # the slope at 6 is 0.96
            dot(c, at(6, 1 + 2.88), WATER)
        elif k == 1:
            poly(c, at, [(0, 9), (10, 1)], IN)
            poly(c, at, [(0, 5), (10, 5)], OUT, dash="dashed")
            dot(c, at(5, 5), WATER, 0.11)
        elif k == 2:
            poly(c, at, [(0, 6), (10, 6)], IN)
            c.path([at(10 * (i / 40) ** 2, 9 * i / 40) for i in range(41)], color=OUT, width=1.6, dash="dashed")
            dot(c, at(10 * (6 / 9) ** 2, 6), WATER, 0.11)
        else:
            curve(c, at, lambda t: 9 * (1 - math.exp(-t / 2.5)), 0, 10, WATER)
            c.segment(at(0, 9), at(10, 9), color=GREY, width=0.9, dash="dashed")
            dot(c, at(7.5, 9 * (1 - math.exp(-3))), WATER)
