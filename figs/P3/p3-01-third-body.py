"""P3, Chapter 1, fig:zer-third-body. The zeroth law with a thermometer, and the nails and the magnet for which the pattern fails."""

from _p3 import STRUT, page, tint
from _p3_01 import GREY, STEEL, WOOD

from chb.figlib import FULL, figure

W, H = FULL, 3.0


def pair(c, x, y, name, colour, w=1.5, h=1.0):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color=colour, width=1.0, fill=tint(colour, 0.7))
    c.text((x, y), STRUT + name)


def nail(c, x, y, length=1.9):
    c.polygon([(x - 0.28, y), (x + 0.28, y), (x + 0.28, y - 0.12), (x - 0.28, y - 0.12)], fill=tint(STEEL, 0.4), color=STEEL, width=0.8)
    c.polygon([(x - 0.1, y - 0.12), (x + 0.1, y - 0.12), (x + 0.1, y - length + 0.25), (x, y - length), (x - 0.1, y - length + 0.25)], fill=tint(STEEL, 0.4), color=STEEL,
              width=0.8)


@figure("p3-01-third-body", size=(W, H), kind="drawing",
        alt="Upper row: body A touches C and nothing flows; body B touches C and nothing flows; so when A touches B, nothing flows. C is a thermometer. Lower row: magnet C holds nail A, magnet C "
            "holds nail B, but nail A does not hold nail B. The pattern does not follow from logic.")
def third(c):
    page(c, W, H)
    xs = (2.6, 6.9, 11.3)
    for x, a, b in zip(xs, "ABA", "CCB", strict=True):
        pair(c, x - 0.75, 6.2, a, STEEL if a == "A" else WOOD)
        pair(c, x + 0.75, 6.2, b, GREY if b == "C" else WOOD)
        c.text((x, 5.3), STRUT + "nothing flows")
    for x in (4.75, 9.05):
        c.text((x, 6.2), STRUT + ("and" if x < 6 else "so"), color="mutedtext")
    c.segment((0.1, 4.75), (13.36, 4.75), color="light", width=0.6)
    for x, name in ((xs[0], "A"), (xs[1], "B")):
        c.polygon([(x - 0.8, 3.7), (x, 3.7), (x, 4.25), (x - 0.8, 4.25)], fill=tint("#BE123C", 0.45), color="ink", width=0.8)
        c.polygon([(x, 3.7), (x + 0.8, 3.7), (x + 0.8, 4.25), (x, 4.25)], fill=tint(GREY, 0.6), color="ink", width=0.8)
        c.text((x + 1.0, 3.97), STRUT + "C", pos="right", gap=0)
        nail(c, x - 0.5, 3.68)
        c.text((x - 0.2, 2.6), STRUT + name, pos="right", gap=0)
        c.text((x, 1.2), STRUT + "C holds " + name)
    nail(c, xs[2] - 0.75, 3.7)
    nail(c, xs[2] + 0.75, 3.0)
    c.text((xs[2] - 0.45, 2.6), STRUT + "A", pos="right", gap=0)
    c.text((xs[2] + 1.05, 1.9), STRUT + "B", pos="right", gap=0)
    c.text((xs[2], 0.75), STRUT + "A does not hold B")
    for x in (4.75, 9.05):
        c.text((x, 3.0), STRUT + ("and" if x < 6 else "but"), color="mutedtext")
