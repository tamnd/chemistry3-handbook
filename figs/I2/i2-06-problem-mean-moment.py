"""I2, Chapter 6, fig:spn-problem-mean. One moment of 3.9, and two solids that could give it."""

from _i2_06 import HUE, METAL, say, tint
from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("i2-06-problem-mean-moment", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views. See: a balance shows the moment 3.9. Do: ten ions of a solid, in P all ten alike, in Q some of one kind and some of another. Symbols: P, three single electrons in each ion; Q, four in some and none in the rest.")
def problem_mean_moment(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.rounded_rect(1.7, 3.6, 8.3, 7.0, 0.3, color=METAL, width=1.3, fill=tint(METAL, 0.85))
    say(see, 5.0, 5.9, "one gram")
    say(see, 5.0, 4.7, "moment 3.9", bold=True)
    for y0, letter, some in ((5.0, "P", None), (1.0, "Q", (0, 2, 3, 5, 6, 9))):
        say(do, 0.7, y0 + 1.6, letter, bold=True)
        for k in range(10):
            x, y = 2.2 + 1.65 * (k % 5), y0 + 0.75 + 1.7 * (k // 5)
            hue = HUE["Cr"] if some is None else HUE["Fe"]
            do.circle((x, y), 0.6, fill=tint(hue, 0.45) if some is None or k in some else "white", color=hue, width=1.2)
            say(do, x, y, "3" if some is None else "4" if k in some else "0", small=True)
    for y, words in ((7.2, "P: ten ions"), (6.1, "3 single each"), (3.4, "Q: some with 4,"), (2.3, "the rest with 0")):
        say(symbols, 5.0, y, words, bold=words[0] in "PQ")
