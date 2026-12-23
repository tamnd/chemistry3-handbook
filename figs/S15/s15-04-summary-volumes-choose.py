"""S15, Chapter 4, fig:kar-summary-volumes-choose. The masses leave two formulas, and the litres choose one."""

from _s15 import GREY, MARK, box, link, page

from chb.figlib import FULL, figure


@figure("s15-04-summary-volumes-choose", size=(FULL, 2.3), kind="map",
        alt="A map with arrows from the left to the right. The scale, 1 g of hydrogen for 8 g of oxygen, leads to two boxes: HO with O = 8, and H2O with O = 16. Under them stands a box with the litres: hydrogen has two halves, and steam has both. "
            "From H2O and from the litres arrows lead to the last box: water is H2O and O = 16. The arrow from HO is dashed and ends at a cross.")
def summary(c):
    page(c, FULL, 2.3)
    scale = box(c, 1.9, 3.95, 3.4, 1.5, ["the scale:", "1 g of hydrogen", "for 8 g of oxygen"])
    ho = box(c, 6.4, 4.95, 2.5, 1.2, [r"\mathrm{HO}", r"\mathrm{O} = 8"], math_label=True)
    h2o = box(c, 6.4, 3.05, 2.5, 1.2, [r"\mathrm{H_2O}", r"\mathrm{O} = 16"], math_label=True)
    litres = box(c, 6.4, 0.95, 5.4, 1.35, ["the litres: hydrogen has", "two halves, and steam has both"], colour=MARK)
    last = box(c, 11.6, 3.05, 2.9, 1.5, [r"\text{water is }\mathrm{H_2O}", r"\mathrm{O} = 16"], colour=MARK, strong=True, math_label=True)
    link(c, scale, ho, colour=GREY)
    link(c, scale, h2o, colour=GREY)
    link(c, h2o, last)
    link(c, litres, last)
    c.segment((7.7, 4.95), (9.3, 4.95), color="muted", width=0.9, dash="dashed")
    for s in (1, -1):
        c.segment((9.45, 4.95 - 0.2 * s), (9.85, 4.95 + 0.2 * s), color="#B91C1C", width=1.8)
