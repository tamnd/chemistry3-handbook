"""S15, Chapter 1, fig:gra-page-to-keep. Three questions, one scale."""

from _s15 import MARK, ONE, STRUT, TWO, WATER, page

from chb.figlib import FULL, figure, tint

assert 1000 / 0.020 == 50_000 and 16 * 1 == 16 and round(0.43 / 2.70 / 100, 4) == 0.0016


@figure("s15-01-summary-count-by-weight", size=(FULL, 2.1), kind="drawing",
        alt="Three boxes. How many: divide the mass by the mass of one; 1000 g by 0.020 g gives 50,000 grains. As many as: equal numbers have the masses in the ratio of single things; 16 g of oxygen and 1 g of hydrogen. "
            "How thick: divide the mass by density and area; 0.43 g of foil gives 0.0016 cm.")
def three(c):
    page(c, FULL, 2.1)
    for x, colour, head, rule, sample in (
        (2.35, ONE, "How many?", r"N = \frac{m}{m_1}", ("1000 g of rice, 0.020 g each:", "50,000 grains")),
        (6.75, TWO, "As many as?", r"\frac{m_A}{m_B} = \frac{m_{1,A}}{m_{1,B}}", ("16 g of O and 1 g of H:", "equal numbers of atoms")),
        (11.15, WATER, "How thick?", r"d = \frac{m}{\rho \, A}", ("0.43 g of foil on 100 cm²:", "0.0016 cm")),
    ):
        c.rounded_rect(x - 2.1, 0.15, x + 2.1, 5.15, 0.12, color=colour, width=1.0, fill=tint(colour, 0.94))
        c.text((x, 4.7), STRUT + head, color=colour)
        c.label((x, 3.2), rule, pos="center")
        c.text((x, 1.35), STRUT + sample[0], size="footnotesize")
        c.text((x, 0.75), STRUT + sample[1], color=MARK)
