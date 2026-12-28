"""T3, Chapter 11, fig:fpr-check-likes. Oil and cake, 200 kg CO2e, three rules."""

from _t3 import GREY, page, says, words
from _t3_11 import shares, table

from chb.figlib import figure

KG = (40, 60)
RULE = {"by mass": (1, 1), "by money, 3.00 and 0.50 euros a kilogram": (3.0, 0.5), "by the heat of burning, 37 and 17 MJ/kg": (37, 17)}
ROWS = [("rule", "oil, 40 kg", "cake, 60 kg")]
for _name, _w in RULE.items():
    _s = shares({k: KG[k] * _w[k] for k in (0, 1)})
    ROWS.append((_name, *(f"{200 * _s[k] / KG[k]:.2f}" for k in (0, 1))))
assert [r[1:] for r in ROWS[1:]] == [("2.00", "2.00"), ("4.00", "0.67"), ("2.96", "1.36")]


@figure("t3-11-check-who-likes-which", size=(5.3, 2.2), kind="drawing",
        alt="A table with the kilograms of carbon dioxide equivalent for one kilogram of oil and of cake. By mass: 2.00 and 2.00. By money, 3.00 and 0.50 euros a kilogram: 4.00 and 0.67. By the heat of burning, 37 and 17 megajoules for a kilogram: 2.96 and 1.36.")
def fig(c):
    page(c, 5.3, 2.2)
    c.rounded_rect(0.2, 1.75, 13.25, 5.4, 0.15, color=GREY, width=0.8)
    table(c, 0.45, 4.95, (7.6, 2.6, 2.3), ROWS, step=0.85)
    words(c, 0.45, 1.25, "kg CO$_2$e for 1 kg of each product", pos="right", colour="mutedtext")
    says(c, 13.2, 0.45, "invented farm with a burden of 200 kg CO$_2$e")
