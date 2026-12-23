"""S15, Chapter 12, fig:sig-check-estimate. A sum on paper and a display that does not fit it."""

from _s15 import MARK, STRUT, page
from _s15_12 import card, display

from chb.figlib import figure

assert f"{0.10 / 18.02:.9f}" == "0.005549390" and int(0.10 / 18.02 * 1e9) == 5549389


@figure("s15-12-check-estimate", size=(5.0, 1.2), kind="drawing",
        alt="A sheet of paper with the sum 0.10 mol times 18.02 g/mol. Beside it a calculator display with 0.005549389.")
def draw(c):
    page(c, 5.0, 1.2)
    card(c, 0.4, 0.4, 6.4, 2.7)
    c.text((3.4, 1.95), STRUT + "mass of the water")
    c.text((3.4, 1.15), STRUT + r"0.10 mol $\times$ 18.02 g/mol")
    c.arrow((6.7, 1.55), (7.6, 1.55), color=MARK)
    display(c, 10.0, 1.55, "0.005549389", w=4.2, h=0.95, size="large")
