"""P7, Chapter 5, fig:nst-silver-hub. One metal and five partners."""

from _p7 import STRUT, page
from _p7_05 import TEN, say

from chb.figlib import FULL, MARK, figure

START = 799.0
PARTNERS = (("silver ions, no partner", 0.0, 0.799), ("ammonia", -7.24, 0.371), ("chloride", -9.75, 0.222), ("bromide", -12.27, 0.073), ("iodide", -16.07, -0.152))
assert all(abs(START + TEN * k - 1000 * e) < 0.8 for _, k, e in PARTNERS)


@figure("p7-05-silver-hub", size=(FULL, 3.2), kind="map",
        alt="A ladder of potentials with five rungs, and lines from one block of silver to each rung. Silver ions 0.799 volts, ammonia 0.371 with 10 to the power -7.24 of free silver ions, "
            "chloride 0.222 with -9.75, bromide 0.073 with -12.27, iodide -0.152 with -16.07. A dashed line marks hydrogen at zero.")
def hub(c):
    page(c, FULL, 3.2)

    def at(e):
        return 1.55 + 5.55 * (e + 0.152) / 0.951
    c.arrow((4.0, 0.7), (4.0, 7.65), width=0.9)
    c.text((4.0, 7.85), STRUT + "potential, V")
    c.path([(0.35, 3.3), (2.0, 3.3), (2.0, 4.5), (0.35, 4.5)], closed=True, width=0.9, fill="#D5DADF", layer=MARK)
    c.text((1.17, 3.9), STRUT + "silver")
    c.segment((3.9, at(0)), (13.1, at(0)), width=0.7, dash="dotted", color="muted")
    c.text((13.1, at(0)), STRUT + "hydrogen, 0", pos="above left", gap=1, color="mutedtext")
    for name, k, e in PARTNERS:
        y = at(e)
        c.segment((2.0, 3.9), (3.98, y), width=0.6, color="muted")
        c.segment((4.0, y), (6.0, y), width=2.2, color="accent")
        c.text((5.0, y), STRUT + f"{e:.3f}".replace("-", "−"), pos="above", gap=1)
        say(c, (6.0, y), name, gap=4)
        c.text((10.0, y), "$1$" if not k else f"$10^{{{k}}}$", pos="right", gap=0)
    c.text((10.4, 7.85), STRUT + "free silver ions")
