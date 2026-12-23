"""S13, Chapter 2, fig:foi-alpha-against-electron. Mass and charge of an alpha particle and an electron."""

from _s13 import ELECTRON, PROTON, electron, page
from _s13_02 import alpha

from chb.figlib import FULL, figure, tint

ALPHA, LIGHT = 4.0015062, 0.00054857991          # u, CODATA 2022, the alpha particle and the electron
TIMES = ALPHA / LIGHT
assert round(TIMES, -2) == 7300


@figure("s13-02-alpha-against-electron", size=(FULL, 1.35), kind="graph",
        alt="Two rows. The alpha particle has a long bar for its mass, 4.0 u, and the charge plus 2. The electron has the mass "
            "0.00055 u, and its bar is thinner than a printed line. Its charge is minus 1.")
def alpha_against_electron(c):
    page(c, FULL, 1.35)
    full, x0 = 5.6, 3.6
    for y, name in ((2.0, "alpha particle"), (0.75, "electron")):
        c.text((0.75, y), name, pos="right", gap=3)
    alpha(c, 0.45, 2.0, 0.24)
    electron(c, 0.45, 0.75, 0.13)
    c.polygon([(x0, 1.72), (x0 + full, 1.72), (x0 + full, 2.28), (x0, 2.28)], fill=tint(PROTON, 0.6), color=PROTON, width=0.8)
    c.text((x0 + full / 2, 2.0), r"4.0 u", pos="center")
    c.text((x0 + 0.1, 0.75), "0.000 55 u: here the bar would be thinner than a hair", pos="right", gap=2)
    assert full * 10 / TIMES < 0.01                                       # mm on paper; a hair has about 0.07 mm
    c.text((x0, 2.75), "mass", pos="right", gap=0)
    c.text((12.2, 2.75), "charge", pos="center")
    c.label((12.2, 2.0), "+2", pos="center", size="large", color=PROTON)
    c.label((12.2, 0.75), "-1", pos="center", size="large", color=ELECTRON)
