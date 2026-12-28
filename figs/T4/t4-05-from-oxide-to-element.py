"""T4, Chapter 5: the part of the oxide that is the element"""

from _t4_05 import chem, figure, FULL, GREY, K_IN_OXIDE, P_IN_OXIDE, page, PHOSPHORUS, POTASSIUM, rect, says, tint, words

H = 2.05


@figure("t4-05-from-oxide-to-element", size=(FULL, H), kind="drawing",
        alt="Two bars of 100 grams. In P2O5 there are 44 grams of phosphorus and 56 of oxygen, in K2O 83 grams of potassium and 17 of oxygen.")
def f(c):
    page(c, FULL, H)
    for y, name, element, share, ink in ((3.6, "P2O5", "phosphorus", P_IN_OXIDE, PHOSPHORUS), (1.5, "K2O", "potassium", K_IN_OXIDE, POTASSIUM)):
        x0, wide = 2.4, 10.6
        words(c, 0.3, y + 0.5, ["100 g of"], pos="right", colour="mutedtext")
        words(c, 0.3, y + 0.05, chem(name), pos="right")
        rect(c, x0, y - 0.15, x0 + wide, y + 0.75, colour=GREY, width=0.9, fill=tint(GREY, 0.92))
        rect(c, x0, y - 0.15, x0 + wide * share, y + 0.75, colour=ink, width=1.0, fill=tint(ink, 0.5))
        words(c, x0 + wide * share / 2, y + 0.3, f"{100 * share:.0f} g {element}")
        words(c, x0 + wide * (1 + share) / 2, y + 0.3, f"{100 * (1 - share):.0f} g oxygen" if share < 0.6 else [f"{100 * (1 - share):.0f} g", "oxygen"], colour="mutedtext")
    says(c, 13.0, 0.5, "computed from the formulas")
