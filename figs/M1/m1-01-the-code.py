"""M1, Chapter 1, fig:btl-the-code. The seven codes with their letters."""

from _m1_01 import group, page, triangle, words

from chb.figlib import FULL, figure

CODES = (("1", "PET", 1.38), ("2", "HDPE", 0.96), ("3", "PVC", 1.4), ("4", "LDPE", 0.92), ("5", "PP", 0.9), ("6", "PS", 1.05), ("7", "other", None))


@figure("m1-01-the-code", size=(FULL, 0.95), kind="drawing",
        alt="Seven triangles in a row with the numbers 1 to 7. Under them stand PET, HDPE, PVC, LDPE, PP, PS and other.")
def code(c):
    page(c, FULL, 0.95)
    for k, (n, t, rho) in enumerate(CODES):
        x, colour = 1.05 + 1.9 * k, "ink" if rho is None else group(rho)
        triangle(c, x, 1.4, 0.72, n, colour=colour)
        words(c, x, 0.55, t, colour)
