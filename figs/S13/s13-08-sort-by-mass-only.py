"""S13, Chapter 8, fig:men-sort-by-mass-only. Sixteen slips in one line in the order of the mass, white and without a pattern."""

from _s13 import page
from _s13_08 import LINE, M1869, OXIDE, mass, slip

from chb.figlib import FULL, figure

assert [M1869[s] for s in LINE] == sorted(M1869[s] for s in LINE)


@figure("s13-08-sort-by-mass-only", size=(FULL, 1.8), kind="drawing",
        alt="Sixteen white slips in a line: lithium 7, beryllium 9.4, boron 11, carbon 12, nitrogen 14, oxygen 16, fluorine 19, sodium 23, "
            "magnesium 24, aluminium 27.4, silicon 28, phosphorus 31, sulfur 32, chlorine 35.5, potassium 39 and calcium 40. Each slip "
            "has the highest oxide at its foot. An arrow leads from the tenth slip to the second line.")
def one_line(c):
    page(c, FULL, 1.8)
    for k, s in enumerate(LINE):
        x, y = (0.2 + 1.26 * k, 2.7) if k < 10 else (2.9 + 1.26 * (k - 10), 0.2)
        slip(c, x, y, s, top=mass(s), low=OXIDE[s] or r"\text{--}", w=1.16, h=1.6)
    c.path([(12.85, 3.5), (13.2, 3.5), (13.2, 2.25), (1.9, 2.25), (1.9, 1.0), (2.75, 1.0)], color="muted", width=1.1, arrow="->")
    c.text((10.75, 1.0), "heavier and heavier", pos="right", size="footnotesize", gap=0)
