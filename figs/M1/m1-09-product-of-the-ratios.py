"""M1, Chapter 9, fig:cop-product-of-the-ratios. The product of the ratios as a scale of the order."""

from _m1_09 import GREY, ONE, beads, page, words
from chb.figlib import FULL, figure


@figure("m1-09-product-of-the-ratios", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A line with the product of the two ratios. At nothing stands a chain with full and open beads in turn, at one a chain without order, above one a chain with long pieces of one kind.")
def product_of_the_ratios(c):
    page(c, FULL, 2.5)
    c.arrow((0.9, 2.2), (12.9, 2.2), color="ink", width=1.3)
    for x, label, text, a, b in ((1.9, "0", "abababababab", "strict change", "each end takes the other"), (6.7, "1", "aababbbabaab", "no memory", "the end does not matter"), (11.3, "above 1", "aaaaaabbbbbb", "long pieces", "each end takes its own")):
        c.segment((x, 2.05), (x, 2.35), color="ink", width=1.3)
        words(c, x, 1.7, label)
        beads(c, x - 5.5 * 0.27, 3.1, text, step=0.27, r=0.1)
        words(c, x, 5.2, a, colour=ONE)
        words(c, x, 4.6, b)
    words(c, 6.7, 0.85, "the product of the two ratios", colour=GREY)
