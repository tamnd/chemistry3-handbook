"""T3, Chapter 10, fig:lca-towel. One service, three ways to do it, and what each way needs."""

from _t3 import ENERGY, GREY, MASS, box, link, page, says, tint, words
from _t3_10 import TOWEL

from chb.figlib import figure


@figure("t3-10-unit-for-a-towel", size=(5.3, 3.3), kind="drawing",
        alt="One service: one pair of hands is dry. Three ways lead to it. Paper: 2 sheets, 4 grams. Warm air: 1.5 kilowatts for 20 seconds. Cloth: one tenth of a wash and one thousandth of a towel. Under them the grams of carbon dioxide equivalent: 5.4, 1.5 and 2.4.")
def fig(c):
    page(c, 5.3, 3.3)
    top = box(c, 6.73, 7.6, 5.6, 0.9, "one pair of hands is dry", strong=True)
    rows = (("paper", ["2 sheets,", "4 g"]), ("warm air", ["1.5 kW", "for 20 s"]), ("cloth", ["1/1000 of a towel,", "1/10 of a wash"]))
    for k, (name, need) in enumerate(rows):
        x = 2.3 + 4.43 * k
        b = box(c, x, 4.9, 3.9, 1.9, [name] + need)
        link(c, b, top)
        words(c, x, 3.1, f"{TOWEL[name]:.1f} g CO$_2$e", size="large")
    words(c, 6.73, 1.7, ["The unit is the pair of hands. It is not the sheet, not the hour", "and not the towel."])
    says(c, 13.2, 0.4, "computed with our habits and factors of 2025")
