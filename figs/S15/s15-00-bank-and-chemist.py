"""S15, Preface, fig:s15-bank-and-chemist. A scale counts the coins of a bag, and in the same way the moles of a powder."""

from _s15 import MARK, ONE, STRUT, bag, coin, open_cup, page, pocket_scale

from chb.figlib import FULL, figure, tint

COIN, IN_BAG, MOLE, IN_CUP = 7.5, 150, 84, 8.4       # g
assert IN_BAG / COIN == 20 and round(IN_CUP / MOLE, 6) == 0.1


@figure("s15-00-bank-and-chemist", size=(FULL, 2.45), kind="drawing",
        alt="Two pocket scales. On the left one stands a shut bag, and the display shows 150 g. One coin has 7.5 g, so there are 20 coins. On the right one stands a cup "
            "with white powder, and the display shows 8.4 g. One mole has 84 g, so there are 0.10 moles.")
def f(c):
    page(c, FULL, 2.45)
    y = 2.0
    c.segment((6.73, 0.3), (6.73, 5.9), color="muted", width=0.6, dash="dashed")
    c.text((3.2, 5.75), STRUT + "in the bank")
    c.text((10.2, 5.75), STRUT + "in chemistry")
    for x, shown in ((2.3, f"{IN_BAG} g"), (9.3, f"{IN_CUP} g")):
        c.segment((x - 1.9, y), (x + 1.9, y), color="muted", width=0.8)
        pocket_scale(c, x, y, shown, 3.0)
    bag(c, 2.3, y + 0.8, 1.9, 2.1)
    coin(c, 5.2, 3.9, 0.36)
    c.text((5.2, 3.25), STRUT + "one coin")
    c.text((5.2, 2.8), STRUT + f"{COIN} g")
    foot = y + 0.8
    c.path([(8.62, foot + 0.02), (9.98, foot + 0.02), (10.02, foot + 0.3), (9.7, foot + 0.52), (9.3, foot + 0.62), (8.9, foot + 0.5), (8.58, foot + 0.3)],
           closed=True, width=0.5, color="#9CA3AF", fill=tint("#9CA3AF", 0.7))
    open_cup(c, 9.3, foot, 2.0, 1.15)
    c.text((9.3, foot + 1.55), STRUT + "baking soda")
    c.text((12.2, 3.25), STRUT + "one mole")
    c.text((12.2, 2.8), STRUT + f"{MOLE} g")
    for x, sign, end in ((3.2, r"\frac{150\ \mathrm{g}}{7.5\ \mathrm{g}}", "20 coins"), (10.2, r"\frac{8.4\ \mathrm{g}}{84\ \mathrm{g/mol}}", "0.10 mol")):
        c.label((x - 0.2, 1.05), sign + r"\;=", pos="left", color=MARK, size="large")
        c.text((x, 1.05), STRUT + end, pos="right", color=ONE, size="large")
