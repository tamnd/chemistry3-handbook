"""T4, Chapter 7: the ring with its purse after the tower, the still picture of ring-for-ammonia."""

from _t4_07 import arrow, chem, GREY, MASS, page, panel, ROUND, says, SODA_INK, tint, unit, words

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-07-ring-step-by-step", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left the five boxes of the ring with numbers, the second one, the tower, is marked. Right the purse after the tower: one lime, two sodium hydrogencarbonate, two ammonium chloride. Below: before the tower it held two salt, one lime, two ammonia, two carbon dioxide, two water.")
def f(c):
    page(c, FULL, H)
    places = {"1 kiln": (1.3, 4.7), "2 tower": (4.1, 4.7), "3 drum": (6.7, 4.7), "4 slaker": (1.3, 2.3), "5 still": (4.1, 2.3)}
    for name, (x, y) in places.items():
        unit(c, x, y, name, w=1.7, h=0.9, colour=SODA_INK if "tower" in name else GREY, strong="tower" in name)
    arrow(c, [(2.2, 4.7), (3.2, 4.7)])
    arrow(c, [(5.0, 4.7), (5.8, 4.7)])
    arrow(c, [(1.3, 4.2), (1.3, 2.8)])
    arrow(c, [(2.2, 2.3), (3.2, 2.3)])
    arrow(c, [(3.7, 4.2), (3.7, 2.8)])
    arrow(c, [(4.5, 2.8), (4.5, 4.2)], "round")
    arrow(c, [(6.7, 5.2), (6.7, 5.9), (4.1, 5.9), (4.1, 5.2)], "round")
    panel(c, 8.2, 1.3, 13.2, 5.9, SODA_INK, 0.95)
    words(c, 10.7, 6.3, "the purse after the tower", colour=SODA_INK)
    for k, (n, what, name) in enumerate(((1, "CaO", "lime"), (2, "NaHCO3", "the white powder"), (2, "NH4Cl", "in the water"))):
        y = 5.0 - 1.35 * k
        for i in range(n):
            c.rounded_rect(8.5 + 0.12 * i, y - 0.4 + 0.1 * i, 10.2 + 0.12 * i, y + 0.3 + 0.1 * i, 0.08, fill="#ffffff", color=MASS, width=1.0)
        words(c, 9.35 + 0.12 * (n - 1), y - 0.05 + 0.1 * (n - 1), chem(what))
        words(c, 11.85, y, name)
    words(c, 5.4, 0.75, "before the tower: " + ", ".join(("2 " + chem("NaCl"), chem("CaO"), "2 " + chem("NH3"), "2 " + chem("CO2"), "2 " + chem("H2O"))))
    says(c, 13.3, 0.35, "counted for two passes")
