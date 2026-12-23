"""P4, Chapter 9, fig:alo-three-views. A thin gas, a hot molecule, and the constant against the pressure."""

from _p4_09 import CURVE, FULL, INK, SMALL, blob, card, frame, math, page, partner, real, text

from chb.figlib import figure

H = 2.5
X = (2.3, 6.7, 11.1)
FAR = ((-1.5, 4.7, 0.5, -0.2), (1.45, 4.85, -0.3, -0.4), (1.5, 1.75, -0.45, 0.25), (-1.45, 1.6, 0.35, 0.4))


@figure("p4-09-three-views-alone", size=(FULL, H), kind="three-views",
        alt="Three pictures. The gas: a cool molecule in the middle, four partners far away from it. One molecule: hot, it shakes. The symbols: the constant against the pressure, a curve that rises and "
            "becomes level.")
def views(c):
    page(c, FULL, H)
    for x, words in zip(X, ("a thin gas", "one hot molecule", "the constant"), strict=True):
        card(c, x - 2.05, 0.3, x + 2.05, 6.05)
        text(c, x, 5.65, words, INK)
    blob(c, X[0], 3.2, 0.2)
    for u, y, dx, dy in FAR:
        partner(c, X[0] + u, y, 0.17, "", (dx, dy), 1.0)
    text(c, X[0], 0.75, "It waits for its gift.", INK, size=SMALL)
    blob(c, X[1], 3.3, 0.42, hot=True)
    text(c, X[1], 0.75, "It shakes, and time runs.", INK, size=SMALL)
    f = frame(c, (-2.5, 4), (-2.9, 0.35), (X[2] - 1.5, 1.5, X[2] + 1.3, 4.7))
    f.axes("", r"\log k", "", "", xticks=(), yticks=(), over=0.25)
    f.curve(lambda x: math.log10(real(10 ** x)), -2.5, 4, color=CURVE, width=2.0)
    text(c, X[2], 0.75, r"$\log p$", INK, size=SMALL)
