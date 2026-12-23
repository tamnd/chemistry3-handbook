"""S13, Chapter 8, fig:men-two-orders-at-once. The mass along the row, the formula down the column."""

from _s13 import page
from _s13_08 import FAMILY, LINE, OXIDE, mass, slip

from chb.figlib import FULL, figure


@figure("s13-08-two-orders-at-once", size=(FULL, 2.7), kind="drawing",
        alt="Three rows of slips: lithium to fluorine, sodium to chlorine, and potassium and calcium. An arrow over the rows points to the right "
            "and says that the mass grows. An arrow on the left points down and says that the formula stays the same. Each column has "
            "one colour.")
def two(c):
    page(c, FULL, 2.7)
    for k, s in enumerate(LINE):
        slip(c, 2.6 + 1.52 * (k % 7), 4.25 - 1.95 * (k // 7), s, top=mass(s), low=OXIDE[s] or r"\text{--}", w=1.4, h=1.8, family=FAMILY[s])
    c.arrow((2.6, 6.35), (13.1, 6.35), color="ink", width=1.6)
    c.text((7.85, 6.65), "the mass grows", size="footnotesize")
    c.arrow((2.2, 6.05), (2.2, 0.35), color="ink", width=1.6)
    for y, t in ((3.75, "the formula"), (3.3, "stays"), (2.85, "the same")):
        c.text((1.98, y), t, pos="left", gap=0, size="footnotesize")
