"""M3, Chapter 12, section 2. Check: three parts between two limits."""

# names
from _m3 import COMPOSITE, curve, page, plot, ring, says, words
from _m3_12 import limits

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("m3-12-check-place-the-point", size=(FULL, H), aspect="auto", kind="graph",
        alt="The two limits of one pair against the share of the stiff solid. At the same share of 0.5 three dots: A close to the lower line, B close to the upper line, C between them.")
def points(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.65, 12.6, 6.2), (0, 1), (0, 100), (0, 0.25, 0.5, 0.75, 1), (0, 25, 50, 75, 100), "share of the stiff solid", "modulus in GPa")
    curve(c, at, lambda v: limits(v, 100)[0], 0, 1, colour=COMPOSITE, width=2.0)
    curve(c, at, lambda v: limits(v, 100)[1], 0, 1, colour=COMPOSITE, width=2.0, n=300)
    for t, v in (("A", 7.5), ("B", 48.5), ("C", 22)):
        x, y = at(0.5, v)
        ring(c, x, y, r=0.12)
        words(c, x + 0.2, y + {"A": 0.2, "B": -0.15, "C": 0.12}[t], rf"\textbf{{{t}}}", pos="right")
    says(c, 13.35, 0.2, "invented, for a solid of 100 GPa in one of 3")
