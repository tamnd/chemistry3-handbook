"""S13, Chapter 3, fig:zed-five-with-ten. Five particles with ten electrons each."""

from _s13 import page
from _s13_03 import atom

from chb.figlib import FULL, figure


@figure("s13-03-five-with-ten", size=(FULL, 1.75), kind="particles",
        alt=("Five particles in a row, each with ten electrons on rings of 2 and 8. The plus in the nucleus is 8, 9, 10, 11 and 12. "
             "They are O 2 minus, F minus, Ne, Na plus and Mg 2 plus."))
def five(c):
    page(c, FULL, 1.75)
    for k, (z, s) in enumerate(((8, "O^{2-}"), (9, "F^-"), (10, "Ne"), (11, "Na^+"), (12, "Mg^{2+}"))):
        x = 1.35 + 2.69 * k
        atom(c, x, 2.9, z, (2, 8), first=0.62, step=0.5, r=0.11, nucleus=0.34)
        c.label((x, 1.0), rf"\mathrm{{{s}}}", pos="center")
        c.text((x, 0.4), f"{z} − 10", pos="center", size="footnotesize", color="mutedtext")
