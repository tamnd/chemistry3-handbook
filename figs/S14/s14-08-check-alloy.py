"""S14, Chapter 8, fig:met-check-alloy. Three layers without names: small atoms in the gaps, all equal, a few larger."""

from _s14_08 import CARBON, COPPER, IRON, STRUT, TIN, ball, packed, page, square

from chb.figlib import FULL, figure

D = 0.86


@figure("s14-08-check-alloy", size=(FULL, 1.95), kind="crystal",
        alt="Three layers of balls. A has light grey balls in square rows with four small black balls in the gaps. B has only equal brown balls in packed rows. C has brown balls in packed rows, and "
            "three of the places have a larger grey ball.")
def check_alloy(c):
    page(c, FULL, 1.95)
    s = 0.84
    for p in square(0.75, 1.4, 4, 4, s):
        ball(c, p, s / 2, IRON)
    for i, j in ((0, 0), (1, 2), (2, 1), (2, 2)):
        ball(c, (0.75 + s * (j + 0.5), 1.4 + s * (i + 0.5)), 0.2 * s, CARBON)
    for k, x in enumerate((4.95, 9.45)):
        for m, p in enumerate(packed(x, 1.4, 4, 4, D)):
            tin = k == 1 and m in (2, 8, 15)
            ball(c, p, D / 2.2 * (1.2 if tin else 1.0), TIN if tin else COPPER)
    for x, name in ((2.0, "A"), (6.45, "B"), (10.95, "C")):
        c.text((x, 0.42), STRUT + name)
