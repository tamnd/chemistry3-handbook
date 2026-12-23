"""S13, Chapter 6, fig:tea-price-tag. What the first price means: from the atom to far away."""

from _s13 import ELECTRON, electron, page
from _s13_06 import OUTER, PRICES, core, crowd

from chb.figlib import FULL, figure


@figure("s13-06-price-tag", size=(FULL, 1.9), kind="drawing",
        alt="On the left a sodium atom: a nucleus with 11 plus and ten electrons around it. A dashed ring marks the place of the "
            "eleventh electron. A long arrow leads from there to an electron on the far right. A price tag hangs on the arrow and "
            "says 5.139 electronvolts.")
def tag(c):
    page(c, FULL, 1.9)
    crowd(c, 1.9, 2.5, 10, 1.1, hole=0.56, r=0.12)
    core(c, 1.9, 2.5, 11)
    c.circle((3.35, 2.5), 0.17, color=ELECTRON, width=0.8, dash="dashed")
    c.arrow((3.65, 2.5), (11.6, 2.5), color=ELECTRON, width=1.6)
    electron(c, 12.1, 2.5, 0.17)
    x, y = 7.4, 1.95
    c.segment((x, 2.5), (x, y), color="ink", width=0.7)
    c.path([(x, y), (x + 1.55, y - 0.42), (x + 1.55, y - 1.4), (x - 1.55, y - 1.4), (x - 1.55, y - 0.42)], closed=True, color="ink", width=0.9, fill=OUTER)
    c.circle((x, y - 0.2), 0.07, color="ink", width=0.6, fill="white")
    c.label((x, y - 0.88), rf"{PRICES['Na'][0]:.3f}\ \mathrm{{eV}}", pos="center")
    c.text((1.9, 4.1), "the electron is here at first")
    c.text((11.3, 3.1), "far away, and at rest")
