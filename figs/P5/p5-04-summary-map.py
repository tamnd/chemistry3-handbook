"""P5, Chapter 4, fig:shk-summary-map. What one line, two lines and four lines of a bond say, and what they leave open."""

from _p5_04 import FULL, GREY, RIGHT, SHAKE, figure, page, say
from _p5_ideas import box, link

H = 3.0


@figure("p5-04-summary-map", size=(FULL, H), kind="story",
        alt="Three rows. One line gives the stiffness of the spring, and does not say whether it is a perfect one. Two lines give the shrinking of the steps and a valley, and do not say its true depth. Four lines test the rule, and do not say what comes farther up.")
def draw(c):
    page(c, FULL, H)
    for x, words in ((1.55, "you have"), (6.2, "you get"), (11.4, "you do not know")):
        say(c, x, 7.1, words, pos="center", color="mutedtext")
    rows = (("one line", ["the stiffness", "of a perfect spring"], ["is the spring perfect?"]),
            ("two lines", ["the shrinking steps,", "a valley, a guess of its depth"], ["how deep is it in truth?"]),
            ("four lines", ["a test: the rule holds", "for the lowest rungs"], ["what comes farther up?"]))
    for k, (have, get, open_) in enumerate(rows):
        y = 5.9 - 2.2 * k
        a = box(c, 1.55, y, 2.5, 1.0, have, SHAKE, strong=True)
        b = box(c, 6.2, y, 5.0, 1.3, get, RIGHT)
        d = box(c, 11.4, y, 3.9, 1.0, open_, GREY)
        link(c, a, b)
        link(c, b, d, dash="dashed")
