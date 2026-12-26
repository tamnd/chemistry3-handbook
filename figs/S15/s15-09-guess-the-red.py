"""S15, Chapter 9, fig:mlr-guess-the-red. A row of cups with no colour yet."""

from _s15 import page
from _s15_09 import DOT, cup, hop, words

from chb.figlib import FULL, figure


@figure("s15-09-guess-the-red", size=(FULL, 1.65), kind="drawing",
        alt="A cup with the word red, and six white cups with the numbers 1 to 6. An arrow with the words 1 spoon goes from each cup to the next one. "
            "The cups have no colour, because you guess it.")
def f(c):
    page(c, FULL, 1.65)
    words(c, 6.67, 3.85, "into each of the cups 1 to 6: nine spoons of clear water")
    for k in range(7):
        x = 1.1 + 1.855 * k
        cup(c, x, 0.8, words_in="red" if k == 0 else "?")
        words(c, x, 0.4, "start" if k == 0 else str(k))
        if k < 6:
            hop(c, x + 0.25, x + 1.6, 2.45, 0.35, "1 spoon" if k in (0, 1) else "", DOT)
