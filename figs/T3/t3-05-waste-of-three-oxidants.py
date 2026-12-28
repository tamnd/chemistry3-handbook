"""T3, Chapter 5, fig:cbr-three-oxidants. Waste for one kilogram by chromium, by peroxide and by oxygen."""

from _t3 import GONE, STRUT, WATER, page, says
from _t3_05 import BY_SALT, BY_WATER, OXYGEN, PEROXIDE, Paper, bar, beside

from chb.figlib import figure


@figure("t3-05-waste-of-three-oxidants", size=(5.3, 2.4), kind="graph", aspect="auto",
     alt="Three bars of waste for one kilogram of product. Chromium trioxide 1.39 kg, of which 1.09 are salt and 0.30 water. Hydrogen peroxide 0.30 kg of water. Oxygen 0.15 kg of water.")
def three(c):
    page(c, 5.3, 2.4)
    p = Paper(c, (3.6, 12.6), (1.35, 5.1), (0, 1.6), (3, 0))
    p.bottom((0, 0.5, 1.0, 1.5), "kilograms left over for 1 kg of product", names=("0", "0.5", "1.0", "1.5"), grid=True)
    k = p.at(1, 0)[0] - p.at(0, 0)[0]
    for i, (t, salt, wet) in enumerate((("chromium trioxide", BY_SALT, BY_WATER), ("hydrogen peroxide", 0, PEROXIDE), ("oxygen", 0, OXYGEN))):
        q = p.at(0, i + 0.5)
        bar(c, q[0], q[1] - 0.33, salt * k, 0.66, GONE, hatch=True)
        bar(c, q[0] + salt * k, q[1] - 0.33, wet * k, 0.66, WATER)
        c.text((q[0] - 0.15, q[1]), STRUT + t, pos="left", gap=0)
        beside(c, (q[0] + (salt + wet) * k, q[1]), f"{salt + wet:.2f}", "right", 0.12)
        if salt:
            c.text((q[0] + salt * k / 2, q[1] + 0.55), STRUT + "a salt of chromium", pos="center", gap=0, color=GONE)
            c.text((q[0] + salt * k + 0.1, q[1] + 0.55), STRUT + "water", pos="right", gap=0, color=WATER)
    says(c, 13.2, 5.75, "computed from the formulas")
