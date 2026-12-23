"""S15, Chapter 12, fig:sig-which-step-hurts. The still of the moving figure which-step-hurts, for the cup, a longer display and a finer scale."""

from _s15 import STRUT, page
from _s15_12 import M_GAS, M_SODA, SAID, SEEN, band, line

from chb.figlib import FULL, figure

MOLAR = 100 * 0.005 * (1 / M_SODA + 1 / M_GAS)
SCALE = 100 * 0.05 / 5.0
assert f"{SCALE + MOLAR:.2f} {SCALE / 10 + MOLAR:.2f}" == "1.02 0.12"


@figure("s15-12-which-step-hurts", size=(FULL, 1.55), kind="graph",
        alt=("Three bars of percents over a line from 0 to 1.2. As it is: a long part for the scale and a thin part for the molar masses, "
             "1.02 percent. More digits on the calculator: the same, 1.02 percent. A scale with steps of 0.01 g: 0.12 percent."))
def draw(c):
    page(c, FULL, 1.55)
    x = line(c, 4.2, 11.4, 0.75, 0.0, 1.2, (0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), digits=1, unit="percent")
    for y, words, scale in ((3.1, "as it is", SCALE), (2.3, "longer calculator display", SCALE), (1.5, "scale with 0.01 g steps", SCALE / 10)):
        c.text((0.2, y), STRUT + words, pos="right")
        band(c, x(0), x(scale), y, SEEN, 0.46)
        band(c, x(scale), x(scale + MOLAR), y, SAID, 0.46)
        c.text((x(scale + MOLAR) + 0.1, y), STRUT + f"{scale + MOLAR:.2f}", pos="right")
    c.text((x(0.5), 3.1), STRUT + "scale")
    c.segment((x(SCALE + MOLAR / 2), 3.4), (x(SCALE + MOLAR / 2), 3.6), color=SAID, width=0.8)
    c.text((x(1.0), 3.75), STRUT + "molar masses")
