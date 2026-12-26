"""F6, Chapter 14, fig:wim-drawings. Children draw a scientist, and who takes a first degree in chemistry, in the United States."""

from _f6_14 import FULL, GREY, TODAY, WOMAN, bar, bold, figure, page, rect, say

ROWS = ((3.15, "1966 to 1977", 0.6), (2.6, "later studies", 28), (1.2, "1966", 19), (0.65, "2015", 48))


@figure("f6-14-drawings-of-scientists", size=(FULL, 1.55), aspect="auto", kind="graph",
        alt="Four bars. Of 100 drawings of a scientist fewer than one showed a woman in the first study, and 28 in the later studies. Of 100 first degrees in chemistry 19 went to women in 1966, and 48 in 2015.")
def drawings(c):
    page(c, FULL, 1.55)
    say(c, 0.2, 3.65, bold("drawings of a scientist that show a woman"), pos="right")
    say(c, 0.2, 1.7, bold("first degrees in chemistry that went to women"), pos="right")
    for k, (y, words, v) in enumerate(ROWS):
        rect(c, 2.6, y - 0.19, 2.6 + 9.6, y + 0.19, "#D1D5DB", "white", 0.7)
        bar(c, 2.6, y, 0.096 * v, 0.38, WOMAN if k < 2 else TODAY, words, "")
        say(c, 2.7 + 0.096 * v, y, rf"{v}\%", pos="right")
    say(c, 12.2, 0.2, r"100\%", color=GREY)
