"""S14, Chapter 8, fig:met-carbon-in-iron. Tin in the place of a copper atom, and carbon in the gaps between iron atoms."""

from _s14_08 import CARBON, COPPER, IRON, STRUT, TIN, ball, packed, page, square

from chb.figlib import FULL, figure

D = 1.12
R = D / 2.2                                                        # a tin atom is 1.2 times as wide and touches its neighbours


@figure("s14-08-carbon-in-iron", size=(FULL, 2.35), kind="crystal",
        alt="Two layers from above. On the left packed brown copper atoms, and two of the places have a larger grey tin atom. On the right light grey iron atoms in square rows, and three "
            "small black carbon atoms sit in the gaps between four iron atoms.")
def carbon_in_iron(c):
    page(c, FULL, 2.35)
    for k, p in enumerate(packed(0.75, 1.55, 4, 5, D)):
        tin = k in (6, 13)
        ball(c, p, 1.2 * R if tin else R, TIN if tin else COPPER)
    for p in square(8.05, 1.55, 4, 5, D * 0.95):
        ball(c, p, D * 0.95 / 2, IRON)
    s = 0.95 * D
    for i, j in ((0, 2), (1, 0), (2, 3)):
        ball(c, (8.05 + s * (j + 0.5), 1.55 + s * (i + 0.5)), 0.4 * s / 2, CARBON)
    c.text((3.2, 0.42), STRUT + "tin in the place of copper")
    c.text((10.2, 0.42), STRUT + "carbon in the gaps of iron")
