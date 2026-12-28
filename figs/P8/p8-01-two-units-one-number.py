from _p8 import ATTRACT, GREY, METAL, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, figure


@figure("p8-01-two-units-one-number", size=(FULL, 2.7), kind="drawing",
        alt="Left, a wire of the length L moves down by the way x, and an arrow shows the force. Right, the same rectangle L times x "
            "is filled, as new area. Below stands force times way equals price times area.")
def two_units(c):
    page(c, FULL, 2.7)
    w, h, y = 3.6, 1.8, 2.35
    for x, words in ((0.9, "force times way"), (8.0, "price times area")):
        c.path([(x, y + h), (x + w, y + h), (x + w, 6.2), (x, 6.2)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
        c.segment((x, y - 0.3), (x, 6.2), color=METAL, width=1.6)
        c.segment((x + w, y - 0.3), (x + w, 6.2), color=METAL, width=1.6)
        c.segment((x - 0.2, y + h), (x + w + 0.2, y + h), color=GREY, width=1.2, dash="dashed")
        c.segment((x - 0.2, y), (x + w + 0.2, y), color="ink", width=2.0)
        c.text((x + w / 2, 1.55), STRUT + words)
        c.text((x + w / 2, y + h + 0.15), "$L$", pos="above", gap=1)
        c.text((x + w + 0.15, y + h / 2), "$x$", pos="right", gap=2)
    c.arrow((2.7, y), (2.7, y + 1.45), color=ATTRACT, width=2.0)
    c.text((2.6, y + 0.8), "$2\\gamma L$", pos="left", color=ATTRACT, gap=3)
    c.path([(8.0, y), (8.0 + w, y), (8.0 + w, y + h), (8.0, y + h)], closed=True, color=None, fill=tint(WATER, 0.5), layer=BACK)
    c.text((8.0 + w / 2, y + 1.1), STRUT + "new area")
    c.text((8.0 + w / 2, y + 0.65), STRUT + "$Lx$ on each face")
    c.text((2.7, 0.75), "$2\\gamma L\\cdot x$")
    c.text((6.25, 0.75), "$=$")
    c.text((9.8, 0.75), "$\\gamma\\cdot 2Lx$")
