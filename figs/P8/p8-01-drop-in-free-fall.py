from _p8 import GREY, STRUT, body, page
from _p8_drop import RAIN, rain

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-01-drop-in-free-fall", size=(FULL, 2.2), kind="drawing",
        alt="Three falling drops on one scale, each with a dashed circle of the same volume. The drop of 1 millimetre fills its circle. "
            "The drop of 3 is a little flat. The drop of 6 is much wider than high and has a flatter bottom.")
def free_fall(c):
    page(c, FULL, 2.2)
    k, y = 0.62, 3.1
    for x, (d, ratio) in zip((1.6, 5.0, 9.8), RAIN, strict=True):
        body(c, [(x + k * p, y + k * q) for p, q in rain(d, ratio)], width=1.2)
        c.circle((x, y), k * d / 2, color=GREY, width=0.8, dash="dashed")
        c.text((x, 0.65), STRUT + f"{d} mm")
    c.segment((12.4, 4.9), (12.4 + k, 4.9), color="ink", width=1.6)
    c.text((12.4 + k / 2, 4.9), STRUT + "1 mm", pos="above", gap=2)
