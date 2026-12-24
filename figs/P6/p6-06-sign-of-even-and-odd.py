"""P6, Chapter 6, fig:oph-signs. The still picture of the moving figure: J = 0, 1 and 2 before and after half a turn."""

from _p6_06 import EVEN, FULL, GREY, MANY, MARK, ODD, SMALL, lobes, page, spin_arrow, words

from chb.figlib import figure

PLUS = {0: ((0, 0.0),), 1: ((0, 0.75),), 2: ((0, 0.75), (0, -0.75))}
MINUS = {0: (), 1: ((0, -0.75),), 2: ((0.35, 0), (-0.35, 0))}


@figure("p6-06-sign-of-even-and-odd", size=(FULL, 3.5), kind="drawing",
        alt="Three functions, before and after half a turn. J = 0 is a circle, all plus, and stays. J = 1 has a plus lobe above and a "
            "minus lobe below; after the turn minus is above. J = 2 has two plus lobes above and below and two small minus "
            "lobes at the sides; after the turn it is the same.")
def f(c):
    page(c, FULL, 3.5)
    for x, s in ((3.7, "$J=0$"), (7.4, "$J=1$"), (11.3, "$J=2$")):
        words(c, x, 8.35, s)
    words(c, 0.3, 6.35, "before", pos="right")
    words(c, 0.3, 2.75, "after half", pos="right")
    words(c, 0.3, 2.3, "a turn", pos="right")
    for j, x in enumerate((3.7, 7.4, 11.3)):
        for y, turn in ((6.35, 0), (2.5, 180)):
            lobes(c, x, y, j, 1.35, turn=turn)
            c.circle((x, y + (1.62 if turn == 0 else -1.62)), 0.09, color=MANY, fill="white", width=1.2, layer=MARK)
            for sign, places, color in (("+", PLUS[j], EVEN), ("−", MINUS[j], ODD)):
                for a, b in places:
                    words(c, x + a, y + (b if turn == 0 else -b), sign, color=color)
        spin_arrow(c, x, 6.35, 1.62, 62, 8, color=MANY, width=1.1)
    for x, s, color in ((3.7, "the same sign", EVEN), (7.4, "the other sign", ODD), (11.3, "the same sign", EVEN)):
        words(c, x, 0.35, s, color=color)
    words(c, 0.3, 4.4, "The ring goes round with the function.", pos="right", size=SMALL, color=GREY)
