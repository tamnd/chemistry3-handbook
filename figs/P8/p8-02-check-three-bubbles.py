from _p8 import EDGE, STRUT, WATER, page, tint
from _p8_curve import bubble

from chb.figlib import FILL, figure

COLOURS = "real"
W = 4.5


@figure("p8-02-check-three-bubbles", size=(W, 1.9), kind="drawing",
        alt="Three balls in one scale: a small blue drop of water with a radius of 1 millimetre, a soap bubble with a radius of 1 millimetre, and a "
            "soap bubble with a radius of 5 millimetres.")
def three(c):
    page(c, W, 1.9)
    y = 2.75
    c.circle((1.6, y), 0.32, color=EDGE, width=1.2, fill=tint(WATER, 0.6), layer=FILL)
    bubble(c, 5.0, y, 0.32, 0.06)
    bubble(c, 9.2, y, 1.6, 0.08)
    for x, name, r in ((1.6, "drop of water", 1), (5.0, "soap bubble", 1), (9.2, "soap bubble", 5)):
        c.text((x, 0.75), STRUT + name)
        c.text((x, 0.3), STRUT + f"$r = {r}$ mm")
