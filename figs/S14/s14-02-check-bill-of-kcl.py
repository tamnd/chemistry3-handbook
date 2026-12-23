"""S14, Chapter 2, fig:giv-check-bill-of-kcl. The bill for potassium and chlorine, with the missing sum left open."""

from _s14_02 import GIVEN, MARK, STRUT, bill, page

from chb.figlib import figure
from chb.figlib import physics as ph


@figure("s14-02-check-bill-of-kcl", size=(4.25, 2.2), kind="energy-profile",
        alt="Three levels of energy. From the level of potassium and chlorine an arrow of 4.34 eV goes up, and an arrow of 3.61 eV comes down. The gap that is left has a question mark.")
def check_bill_of_kcl(c):
    page(c, 4.25, 2.2)
    f = ph.Frame(c, (0, 10), (0, 5.2), box=(0.4, 0.95, 10.6, 5.0))
    left, *_ = bill(c, f, 4.34, GIVEN, "", "", False)
    c.text(f(1.2, -0.47), STRUT + "K and Cl")
    c.label(f(4.25, 4.34 + 0.42), r"\mathrm{K^{+}},\ \text{one electron, Cl}", pos="center")
    c.label(f(7.45, left + 0.42), r"\mathrm{K^{+}}\ \text{and}\ \mathrm{Cl^{-}}", pos="center")
    c.label(f(8.9, left / 2), "?", pos="center", color=MARK, size="Large")
