"""T4, Chapter 5: one bag read as a label and as elements"""

from _t4_05 import arrow, bag, chem, figure, FULL, GREY, K_IN_OXIDE, NITROGEN, P_IN_OXIDE, page, PHOSPHORUS, POTASSIUM, rect, says, SOIL, tint, words

H = 2.7


@figure("t4-05-bag-in-letters", size=(FULL, H), kind="drawing",
        alt="On the left a bag of 50 kg with N 15, P2O5 15 and K2O 15. On the right a bar of 50 kg: 7.5 kg of nitrogen, 3.3 kg of phosphorus, 6.2 kg of potassium and 33.0 kg of what comes with them.")
def f(c):
    page(c, FULL, H)
    c.path([(1.0, 0.9), (0.85, 3.4), (1.1, 6.0), (5.3, 6.0), (5.55, 3.4), (5.4, 0.9)], closed=True, color=SOIL, width=1.3, fill=tint(SOIL, 0.9))
    c.segment((1.1, 5.6), (5.3, 5.6), color=SOIL, width=0.9, dash="dashed")
    words(c, 3.2, 5.1, "50 kg")
    for k, (letter, ink, below) in enumerate((("N", NITROGEN, "N"), ("P", PHOSPHORUS, "P2O5"), ("K", POTASSIUM, "K2O"))):
        x = 1.75 + 1.45 * k
        rect(c, x - 0.6, 1.6, x + 0.6, 4.5, colour=ink, width=1.0, fill=tint(ink, 0.88))
        words(c, x, 4.0, letter, colour=ink)
        words(c, x, 3.1, "15")
        words(c, x, 2.1, chem(below), colour="mutedtext")
    arrow(c, [(6.0, 3.4), (7.4, 3.4)])
    x0, x1, foot, unit_ = 8.2, 10.0, 0.9, 5.1 / 50
    y = foot
    n = 7.5
    for kg, ink, name in ((n, NITROGEN, "nitrogen"), (n * P_IN_OXIDE, PHOSPHORUS, "phosphorus"), (n * K_IN_OXIDE, POTASSIUM, "potassium"), (50 - n * (1 + P_IN_OXIDE + K_IN_OXIDE), GREY, "their company")):
        rect(c, x0, y, x1, y + kg * unit_, colour=ink, width=1.0, fill=tint(ink, 0.5 if ink != GREY else 0.9))
        words(c, 10.25, y + kg * unit_ / 2, f"{kg:.1f} kg {name}", pos="right", colour=ink if ink != GREY else "mutedtext")
        y += kg * unit_
    words(c, 9.1, 6.3, "in the bag")
    words(c, 3.2, 6.45, "on the bag")
    says(c, 13.3, 0.3, "computed from the label")
