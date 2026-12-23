"""S15, Chapter 12, fig:sig-ten-digits-two-digits. The long display of a calculator beside a recipe with two digits."""

from _s15 import STRUT, page, pocket_scale, spoon
from _s15_12 import card, display, gas

from chb.figlib import FULL, figure, tint

assert f"{gas(5.0):.9f}" == "2.619331032"


@figure("s15-12-ten-digits-two-digits", size=(FULL, 1.75), kind="drawing",
        alt=("A calculator with the display 2.619331032, which has ten digits. Beside it a recipe with the line baking soda, 5.0 g, and a "
             "pocket scale that shows 5.0 g, which has two digits."))
def draw(c):
    page(c, FULL, 1.75)
    c.rounded_rect(0.7, 0.55, 5.3, 4.3, 0.2, width=1.0, fill=tint("ink", 0.8))
    display(c, 3.0, 3.65, "2.619331032", w=4.0, h=0.8, size="large")
    for i in range(4):
        for j in range(3):
            c.rounded_rect(1.0 + 1.03 * i, 0.8 + 0.76 * j, 1.8 + 1.03 * i, 1.35 + 0.76 * j, 0.08, width=0.6, fill="white")
    c.text((3.0, 0.22), STRUT + "ten digits")
    card(c, 7.1, 0.55, 12.8, 4.3)
    c.text((9.95, 3.85), STRUT + "recipe")
    c.text((9.95, 3.2), STRUT + "baking soda, 5.0 g", size="large")
    pocket_scale(c, 9.95, 1.0, "5.0 g", w=3.0)
    spoon(c, 9.75, 2.1, w=1.9)
    c.text((9.95, 0.22), STRUT + "two digits")
