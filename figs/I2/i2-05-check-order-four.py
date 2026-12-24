"""I2, Chapter 5, fig:hue-check-order. Four complexes and four bands for a check question."""

from _i2_05 import formula, light, page, square
from chb.figlib import FULL, figure

COLOURS = "real"
LEFT = ("[Cr(en)_3]^{3+}", "[CrF_6]^{3-}", "[Cr(CN)_6]^{3-}", "[Cr(H_2O)_6]^{3+}")
RIGHT = (376, 463, 575, 623)


@figure("i2-05-check-order-four", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two columns of four cards. Left: 1, chromium with three en. 2, chromium with six fluoride. 3, chromium with six cyanide. 4, chromium with six water. Right: A, first band at "
            "376 nm. B, 463 nm. C, 575 nm. D, 623 nm.")
def check_order_four(c):
    page(c, FULL, 1.75)
    for k, (words, nm) in enumerate(zip(LEFT, RIGHT, strict=True)):
        y = 3.85 - 1.05 * k
        c.rounded_rect(1.4, y - 0.42, 5.6, y + 0.42, 0.12, color="muted", fill="white", width=1.0)
        c.text((1.7, y), rf"\strut \textbf{{{k + 1}}}", pos="right", gap=0)
        c.text((3.7, y), r"\strut " + formula(words), gap=0)
        c.rounded_rect(8.0, y - 0.42, 12.2, y + 0.42, 0.12, color="muted", fill="white", width=1.0)
        c.text((8.3, y), rf"\strut \textbf{{{'ABCD'[k]}}}", pos="right", gap=0)
        c.text((9.1, y), rf"\strut top at {nm} nm", pos="right", gap=0)
        if nm >= 400:
            square(c, 11.75, y, light(nm), 0.5)
