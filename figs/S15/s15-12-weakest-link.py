"""S15, Chapter 12, fig:sig-weakest-link. The sum of the cup as a chain with one thin ring."""

from _s15 import GREY, MARK, STRUT, page
from _s15_12 import SAID, gas

from chb.figlib import FULL, figure

assert f"{gas(5.0):.1f}" == "2.6"


@figure("s15-12-weakest-link", size=(FULL, 1.25), kind="drawing",
        alt=("A chain of three rings. The first ring is thin and holds 5.0 g, with two digits. The two others are thick and hold 84.01 g/mol "
             "and 44.01 g/mol, with four digits each. An arrow goes to the result, 2.6 g, with two digits."))
def draw(c):
    page(c, FULL, 1.25)
    for x, words, digits, width in ((2.0, "5.0 g", "2 digits", 1.1), (5.35, r"$\div$ 84.01 g/mol", "4 digits", 4.5), (8.7, r"$\times$ 44.01 g/mol", "4 digits", 4.5)):
        c.rounded_rect(x - 1.85, 1.2, x + 1.85, 2.7, 0.75, width=width, color=SAID if width < 2 else GREY)
        c.text((x, 1.95), STRUT + words)
        c.text((x, 0.7), STRUT + digits)
    c.arrow((10.75, 1.95), (11.5, 1.95), color=MARK)
    c.text((12.4, 1.95), STRUT + "2.6 g", size="large")
    c.text((12.4, 0.7), STRUT + "2 digits")
