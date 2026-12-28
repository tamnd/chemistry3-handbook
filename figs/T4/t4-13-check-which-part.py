"""T4, Chapter 13: a check question about aluminium"""

from _t4_13 import bar, EQUATION, figure, FIRE, FULL, page, says, SPLIT, tonne, words, works

H = 1.6


@figure("t4-13-check-which-part", size=(FULL, H), kind="graph",
        alt="One bar for a tonne of aluminium: 1.22 tonnes of carbon dioxide from the equation and none from a fire.")
def f(c):
    page(c, FULL, H)
    bar(c, 2.6, 2.3, 2.6 + 6.5 * SPLIT["aluminium"][0], 3.3, EQUATION)
    words(c, 2.6 + 3.25 * SPLIT["aluminium"][0], 2.8, "equation 1.22 t")
    c.segment((2.6, 1.9), (2.6, 3.7), width=1.0)
    words(c, 2.45, 2.8, "aluminium", pos="left")
    words(c, 10.75, 2.8, "fire 0", pos="right", colour=FIRE)
    words(c, 6.7, 1.25, "t of carbon dioxide for a tonne, at the works")
    says(c, 13.3, 0.35, "computed from the equation")
