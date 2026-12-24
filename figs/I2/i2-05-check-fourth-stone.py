"""I2, Chapter 5, fig:hue-check-stone. The measured spectrum of a fourth stone with chromium, a chrysoberyl, for a check question."""

import numpy as np
from _i2_05 import GREY, Strip, W, page, stone, top
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-check-fourth-stone", size=(FULL, 1.9), aspect="auto", kind="spectrum",
        alt="A measured spectrum from 400 to 700 nm with two broad hills. The first has its top at 414 nm, the second at 596 nm. Between them, near 490 nm, little is taken, and at 700 nm also little.")
def check_fourth_stone(c):
    page(c, FULL, 1.9)
    a, s = stone("chrysoberyl-b"), Strip(c, 1.2, 12.0)
    a = a / a[(W >= 400) & (W <= 700)].max()
    s.curve(1.5, 4.0, a, 1.05, color=GREY, fill="#E2E8F0")
    s.rainbow(0.95, 1.45)
    s.ticks(0.9)
    for nm in (414, 596):
        c.text((s.x(nm), 1.5 + 2.5 * float(np.interp(nm, W, a)) / 1.05 + 0.3), rf"\strut {nm}", gap=0)
    assert abs(top("chrysoberyl-b", 390, 450) - 414) < 1.5 and abs(top("chrysoberyl-b", 540, 660) - 596) < 1.5
