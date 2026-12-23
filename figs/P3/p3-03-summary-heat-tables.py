"""P3, Chapter 3, fig:tab-summary. From one burning to a table, and from the table to a furnace and a flame."""

from _p3_03 import COLD, HEAT, MATTER, STOCK, page, words
from _p3_ideas import box, link

from chb.figlib import FULL, figure


@figure("p3-03-summary-heat-tables", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A map. A rise in kelvin, corrected for the room, times the heat capacity gives Delta U; counting the gas gives Delta H; Hess's law gives the table. From the table one "
            "way leads to another temperature, with Delta C p, and one to a flame, where no heat leaves.")
def summary(c):
    page(c, FULL, 3.5)
    a = box(c, 1.75, 7.0, 3.1, 1.3, ["the rise in K", "from two lines"], HEAT)
    b = box(c, 6.73, 7.0, 3.1, 1.3, [r"$\Delta U$", "closed vessel"], HEAT)
    d = box(c, 11.7, 7.0, 3.1, 1.3, [r"$\Delta H$", "open vessel"], HEAT)
    link(c, a, b, "")
    link(c, b, d, "")
    words(c, 4.25, 7.45, r"$\times\, C$")
    words(c, 4.25, 6.55, "less fuse", "mutedtext", size="footnotesize")
    words(c, 9.22, 7.42, r"$+RT\,\Delta n$")
    words(c, 9.22, 6.55, "count gas", "mutedtext", size="footnotesize")
    t = box(c, 6.73, 3.95, 6.6, 1.5, [r"the table, $\Delta_\mathrm{f}H^\circ$ at 25 °C", "a net: each value hangs on others", "the elements have zero, by choice"], STOCK, strong=True)
    link(c, d, t, "")
    words(c, 11.0, 5.3, "go round (Hess)", STOCK)
    e = box(c, 2.9, 1.15, 5.0, 1.4, ["another temperature", r"$\mathrm{d}\Delta H/\mathrm{d}T = \Delta C_p$"], COLD)
    f = box(c, 10.55, 1.15, 5.0, 1.4, ["a flame: no heat leaves", "the products take all of it"], MATTER)
    link(c, t, e, "")
    link(c, t, f, "")
    words(c, 2.5, 2.6, "products cost more or less", COLD, size="footnotesize")
    words(c, 11.0, 2.6, "how hot can it get?", MATTER, size="footnotesize")
