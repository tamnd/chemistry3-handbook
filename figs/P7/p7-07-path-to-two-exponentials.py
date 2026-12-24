"""P7, Chapter 7, fig:btv-path-to-two-exponentials. From the height of a hill to the equation."""

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-07-path-to-two-exponentials", size=(FULL, 3.3), kind="story",
        alt="A map with arrows. At the top left the hill at rest, at the top right the voltage. Both lead to the tilted hill. From there two arrows "
            "go down, one to the height for the oxidation, which gives a growing exponential, and one to the height for the reduction, which gives "
            "a falling exponential. Both end in one box: the difference is the current.")
def path(c):
    page(c, FULL, 3.3)
    rest = box(c, 2.3, 7.75, 3.6, 0.7, "the hill at rest")
    volts = box(c, 11.1, 7.75, 3.8, 0.7, r"the voltage $\eta$", strong=True)
    hill = box(c, 6.7, 6.2, 5.6, 1.1, [r"left side down by $F\eta$", r"top down by $(1-\alpha)F\eta$"])
    ox = box(c, 3.2, 4.0, 5.4, 1.1, ["height for the oxidation", r"lower by $(1-\alpha)F\eta$"], OXIDIZED)
    red = box(c, 10.2, 4.0, 5.4, 1.1, ["height for the reduction", r"higher by $\alpha F\eta$"], REDUCED)
    out = box(c, 3.2, 2.1, 3.6, 0.85, r"$\mathrm{e}^{(1-\alpha)F\eta/RT}$", OXIDIZED)
    back = box(c, 10.2, 2.1, 3.6, 0.85, r"$\mathrm{e}^{-\alpha F\eta/RT}$", REDUCED)
    end = box(c, 6.7, 0.6, 5.6, 0.8, r"$j = j_0 \times$ the difference", strong=True)
    link(c, rest, hill)
    link(c, volts, hill)
    link(c, hill, ox)
    link(c, hill, red)
    link(c, ox, out)
    link(c, red, back)
    link(c, out, end)
    link(c, back, end)
    c.text((3.4, 3.0), STRUT + "exponent", pos="right", gap=0)
    c.text((10.4, 3.0), STRUT + "exponent", pos="right", gap=0)
