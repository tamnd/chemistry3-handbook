"""F3, Chapter 7, fig:rep-digits-in-grey. The digits of a mean, each as dark as the chance that it stands."""

from _f3_07 import MEAN, chance, tint

from chb.figlib import FULL, figure

DIGITS = "2.3000775"


def shade(p):
    """Dark for a chance of 1, light for 0, and never so light that the digit cannot be read."""
    return tint("ink", 0.72 * (1 - p))


@figure("f3-07-digits-in-grey", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="The number 2.3000775 in large digits. The first three digits are black, the next is grey, and the last four are light grey. "
            "Under the decimals stand the chances: 100, 100, 42, 4 and 0.4 percent, and less than 0.1 percent for the last two.")
def digits_in_grey(c):
    x = 2.75
    for i, d in enumerate(DIGITS):
        k = i - 1                                     # the place after the point
        p = 1.0 if k < 1 else chance(k)
        if d == ".":
            c.text((x - 0.42, 2.8), ".", pos="center", size="Huge")
            continue
        c.text((x, 3.0), d, pos="center", size="Huge", color=shade(p))
        if k >= 1:
            q = 100 * p
            words = "less than 0.1" if q < 0.1 else (f"{q:.0f}" if q >= 1 else f"{q:.1f}")
            if q < 0.1:
                if k == 6:
                    c.text((x + 0.75, 1.55), words, pos="center", size="footnotesize")
            else:
                c.text((x, 1.55), words, pos="center", size="footnotesize")
            c.segment((x, 2.05), (x, 2.3), width=0.5)
        x += 0.75 if i == 0 else 1.5
    c.text((x - 0.3, 3.0), "g", pos="center", size="Large")
    c.text((2.45, 0.75), "chance in percent that the true value, rounded here, gives the same number", pos="right", gap=0, color=MEAN)
