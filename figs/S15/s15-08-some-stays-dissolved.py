"""S15, Chapter 8, fig:yld-some-stays-dissolved. The ions in the clear water under the filter."""

from _s15 import WATER, page

from chb.figlib import FULL, figure, tint
from chb.figlib import particles as pt

IONS = {"Ca^2+": 1, "CO3^2-": 1, "Na+": 8, "Cl-": 8}
assert pt.total(IONS)[1] == 0


@figure("s15-08-some-stays-dissolved", size=(FULL, 1.75), kind="particles",
        alt="A box of clear water with eight sodium ions, eight chloride ions, one calcium ion and one carbonate ion, far apart. The key beside it names the four ions. Not to scale, the water is not drawn.")
def f(c):
    page(c, FULL, 1.75)
    v = pt.box(c, 0.3, 0.3, 8.6, 4.15, fill=tint(WATER, 0.92))
    pt.fill(c, v, IONS, r=0.34, seed=4, show="symbol")
    for k, (s, words) in enumerate((("Ca^2+", "of the product"), ("CO3^2-", "of the product"), ("Na+", "of the salt"), ("Cl-", "of the salt"))):
        y = (3.95, 2.95, 1.95, 1.2)[k]
        pt.molecule(c, (9.55, y), s, r=0.34, show="symbol")
        c.text((10.35, y), f"${pt.tex(s)}$ {words}", pos="right")
    c.text((9.2, 0.62), "not to scale", pos="right", color="mutedtext")
    c.text((9.2, 0.22), "water not drawn", pos="right", color="mutedtext")
