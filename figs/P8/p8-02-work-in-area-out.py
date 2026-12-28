import math

from _p8 import ATTRACT, EDGE, GREY, REPEL, STRUT, WATER, page, tint
from _p8_curve import arc

from chb.figlib import BACK, FILL, FULL, figure

COLOURS = "real"

# a drop of water with r = 1.0 mm at 25 °C that grows by 1.0 µm
WORK = 144.0 * 4 * math.pi * 1e-3 ** 2 * 1e-6
PRICE = 0.0720 * 8 * math.pi * 1e-3 * 1e-6
assert abs(WORK / PRICE - 1) < 1e-9 and f"{WORK * 1e9:.1f}" == "1.8"


@figure("p8-02-work-in-area-out", size=(FULL, 2.9), kind="drawing",
        alt="Left, a drop with arrows that push outwards, and below it an orange bar for the work of the extra pressure. Right, the "
            "same drop with a thin blue shell, and below it a blue bar for the price of the new area. Both bars have the length "
            "of 1.8 nanojoules.")
def bill(c):
    page(c, FULL, 2.9)
    for x in (3.3, 10.1):
        c.circle((x, 4.9), 1.25, color=EDGE, width=1.1, fill=tint(WATER, 0.78), layer=FILL)
    for a in range(0, 360, 45):
        c.arrow(arc(3.3, 4.9, 0.55, a, a + 1)[0], arc(3.3, 4.9, 1.2, a, a + 1)[0], color=REPEL, width=1.4)
    c.text((3.3, 4.9), r"$\Delta p$")
    c.circle((10.1, 4.9), 1.5, color=ATTRACT, width=1.6, fill=tint(ATTRACT, 0.7), layer=BACK)
    c.text((3.3, 6.85), STRUT + "work of the extra pressure")
    c.text((10.1, 6.85), STRUT + "price of the new area")
    c.text((3.3, 2.75), r"$\Delta p\cdot4\pi r^2\,\mathrm{d}r$")
    c.text((10.1, 2.75), r"$\gamma\cdot8\pi r\,\mathrm{d}r$")
    c.text((6.7, 2.75), "$=$")
    for x, ink in ((3.3, REPEL), (10.1, ATTRACT)):
        c.polygon([(x - 2.2, 1.55), (x + 2.2, 1.55), (x + 2.2, 2.1), (x - 2.2, 2.1)], fill=tint(ink, 0.35), color=ink, width=1.0)
        c.text((x, 1.82), "1.8 nJ")
    c.text((6.7, 0.75), STRUT + "a drop of water, 1.0 mm in radius, that grows by 1.0 µm", color=GREY)
