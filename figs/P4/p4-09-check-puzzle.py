"""P4, Chapter 9, fig:alo-check-puzzle. Three observations on a gas that falls apart, without a comment."""

from _p4_09 import COOL, CURVE, FULL, INK, SMALL, blob, card, frame, halves, math, page, text, tint

from chb.figlib import figure

H = 2.5
X = (2.3, 6.7, 11.1)


@figure("p4-09-check-puzzle", size=(FULL, H), kind="three-views",
        alt="Three cards. 1: the blue colour of a gas in a flask goes away. 2: the constant against the temperature, a curve that rises more and more steeply. 3: one molecule in front of the arrow, "
            "two pieces and a small molecule after it, all of them gases.")
def puzzle(c):
    page(c, FULL, H)
    for i, x in enumerate(X):
        card(c, x - 2.05, 0.3, x + 2.05, 6.05)
        text(c, x - 1.7, 5.65, str(i + 1), INK)
    text(c, X[0] + 0.15, 5.65, "The colour goes.", INK, size=SMALL)
    text(c, X[1] + 0.2, 5.65, "The constant rises.", INK, size=SMALL)
    text(c, X[2] + 0.15, 5.65, "A new gas comes.", INK, size=SMALL)
    for x, k in ((X[0] - 1.0, COOL), (X[0] + 1.0, None)):
        c.circle((x, 2.75), 0.72, n=80, color=INK, fill="white" if k is None else tint(k, 0.45), width=1.2)
        c.path([(x - 0.17, 3.43), (x - 0.17, 4.05), (x + 0.17, 4.05), (x + 0.17, 3.43)], color=INK, width=1.2)
    c.arrow((X[0] - 0.2, 2.75), (X[0] + 0.2, 2.75), color=INK, width=1.0)
    text(c, X[0] - 1.0, 1.55, "early", INK, size=SMALL)
    text(c, X[0] + 1.0, 1.55, "late", INK, size=SMALL)
    f = frame(c, (0, 1), (0, 1), (X[1] - 1.45, 1.45, X[1] + 1.35, 4.35))
    f.axes("", "k", "", "", xticks=(), yticks=(), over=0.25)
    f.curve(lambda u: 0.93 * math.exp(3.6 * (u - 1)), 0, 1, color=CURVE, width=1.8)
    text(c, X[1], 1.0, "temperature", INK, size=SMALL)
    blob(c, X[2], 4.2, 0.24)
    c.arrow((X[2], 3.55), (X[2], 2.95), color=INK, width=1.0)
    halves(c, X[2] - 0.65, 2.1, 0.22, 0.42, 0)
    c.circle((X[2] + 1.05, 2.1), 0.17, n=50, color=INK, fill=tint(INK, 0.6), width=1.0)
    c.circle((X[2] + 1.33, 2.1), 0.17, n=50, color=INK, fill=tint(INK, 0.6), width=1.0)
    text(c, X[2], 1.15, "all of them are gases", INK, size=SMALL)
