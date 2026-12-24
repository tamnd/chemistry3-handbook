"""B1, Chapter 10, fig:swe-which-relative. Beta-galactose, beta-allose and alpha-mannose as chairs without names."""

from _b1 import page
from _b1_10 import Chair, tag
from chb.figlib import FULL, figure

H = 1.6


@figure("b1-10-check-which-relative", size=(FULL, H), kind="structure",
        alt="Three chairs with the letters A, B and C. In A one OH group is upright, at carbon 4. In B one OH group is upright, at carbon 3. In C two OH groups are upright, at carbon 1 and carbon 2. All other groups point outward. The carbon atom with two oxygen atoms has a green disc.")
def f(c):
    page(c, FULL, H)
    for x, letter, sugar, form in ((2.15, "A", "gal", "b"), (6.75, "B", "all", "b"), (11.2, "C", "man", "a")):
        tag(c, letter, x - 2.0, 3.7)
        Chair(c, x, 2.0, sugar, form, size=1.02)
