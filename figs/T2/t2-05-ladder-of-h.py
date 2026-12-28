"""T2, Chapter 5, fig:cnv-ladder-of-h. Typical coefficients from air at rest to steam that falls as drops, with their films."""

from _t2 import GREY, HEAT, MOLECULES, STILL, WATER, words
from _t2_05 import BACK, H_PIPE, math, page, rect, ten, tint

from chb.figlib import FULL, figure

AIR, WET, STEAM = 0.0257, 0.60, 0.68                                # W/(m K): air and water of 20 °C, water of 100 °C
ROWS = ((4.2, "air at rest at a wall of 0.3 m", MOLECULES, AIR), (45, "air at 10 m/s in a pipe of 20 mm", MOLECULES, AIR),
        (80, "air at 30 m/s along a plate of 1 m", MOLECULES, AIR), (570, "water at rest round a warm pipe", WATER, WET),
        (H_PIPE, "water at 0.8 m/s in a pipe of 25 mm", WATER, WET), (4000, "water in a tea kettle", HEAT, STEAM),
        (34500, "water at 10 m/s in a pipe of 20 mm", WATER, WET), (160000, "steam that falls as drops", HEAT, STEAM))


def film(h, lam):
    mm = 1000 * lam / h
    return f"{mm:.2g} mm" if mm > 0.1 else f"{1000 * mm:.2g} µm"


@figure("t2-05-ladder-of-h", size=(FULL, 3.3), kind="graph",
        alt="Eight bars on an axis in powers of ten, from 4 for air at rest to 160,000 for steam that falls as drops. The bars for air "
            "end below 100, and those for water start near 600. The films beside them go from 6 millimetres to 4 thousandths of a "
            "millimetre.")
def views(c):
    page(c, FULL, 3.3)
    x0, x1 = 6.1, 11.6
    at = lambda h: x0 + (x1 - x0) * math.log10(h) / 5.3                                           # noqa: E731
    for k in range(0, 6):
        c.segment((at(10**k), 1.25), (at(10**k), 7.45), color=tint(GREY, 0.65), width=0.5, layer=BACK)
        words(c, at(10**k), 0.95, ten(k))
    words(c, (x0 + x1) / 2, 0.4, "$h$ in W/(m² K)")
    words(c, 12.6, 7.85, "the film", colour=STILL)
    for i, (h, name, ink, lam) in enumerate(ROWS):
        y = 7.1 - 0.76 * i
        words(c, x0 - 0.15, y, name, pos="left")
        rect(c, x0, y - 0.2, at(h), y + 0.2, colour=ink, fill=ink, k=0.35, width=0.6)
        words(c, 12.6, y, film(h, lam), colour=STILL)
    c.segment((x0, 1.25), (x0, 7.45), color="ink", width=0.9)
