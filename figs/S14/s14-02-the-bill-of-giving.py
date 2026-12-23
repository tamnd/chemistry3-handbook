"""S14, Chapter 2, fig:giv-the-bill-of-giving. The bill for one electron from sodium to chlorine, atoms far apart."""

from _s14_02 import GIVEN, MARK, STRUT, TAKEN, bill, page

from chb.figlib import figure
from chb.figlib import physics as ph


@figure("s14-02-the-bill-of-giving", size=(4.75, 2.5), kind="energy-profile",
        alt="Three levels of energy. From the level of the two atoms a long arrow of 5.14 eV goes up. From there a shorter arrow of 3.61 eV goes down. "
            "It ends above the first level, and the gap of 1.53 eV is marked as missing.")
def the_bill_of_giving(c):
    page(c, 4.75, 2.5)
    f = ph.Frame(c, (0, 11), (0, 6), box=(0.5, 0.95, 11.6, 5.75))
    left, *_ = bill(c, f, TAKEN, GIVEN, "", "", True)
    c.text(f(1.2, -0.45), STRUT + "Na and Cl")
    c.label(f(4.25, TAKEN + 0.42), r"\mathrm{Na^{+}},\ \text{one electron, Cl}", pos="center")
    c.label(f(7.75, left + 0.42), r"\mathrm{Na^{+}}\ \text{and}\ \mathrm{Cl^{-}}", pos="center")
    c.arrow(f(8.2, 0), f(8.2, left), color=MARK, width=1.4)
    c.arrow(f(8.2, left), f(8.2, 0), color=MARK, width=1.4)
    c.label(f(8.75, left / 2), rf"{left:.2f}\,\mathrm{{eV}}\ \text{{missing}}", pos="right", color=MARK)
