"""O1, Chapter 11, fig:cjg-two-clouds. Ethyne with its two pi clouds, seen from three sides."""

from _o1_11 import FIRST, SECOND, clouds, mol, page, words

from chb.figlib import FULL, figure

H = 1.9
COLOURS = "real"
UP, OVER = (0, 1, 0), (0, 0, 1)


@figure("o1-11-two-clouds-one-rod", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Ethyne four times, a straight rod of two hydrogen and two carbon atoms. First with a green cloud above and below the rod, then "
            "with a red cloud in front and behind, then with both. Last it is seen from its end: the two clouds lie round the rod "
            "like the arms of a cross.")
def rod(c):
    page(c, FULL, H)
    m = mol("ethyne")
    green, red = (2, 1, UP, FIRST), (2, 1, OVER, SECOND)
    for x, bonds, turn, text in ((1.75, [green], 28, "above and below"), (5.3, [red], 28, "in front, behind"), (8.75, [green, red], 28, "both"),
                                 (11.9, [green, red], 86, "from the end")):
        clouds(c, m, bonds, turn=turn, tilt=18 if turn < 80 else 4, scale=0.88, at=(x, 2.75))
        words(c, x, 0.45, text)
