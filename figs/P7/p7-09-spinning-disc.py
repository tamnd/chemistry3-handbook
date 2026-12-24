"""P7, Chapter 9, fig:way-spinning-disc. A disc electrode in a glass, and the way of the water."""

from _p7 import METAL, STRUT, WATER, liquid, page, tint, vessel
from _p7_09 import MARK

from chb.figlib import FULL, figure


@figure("p7-09-spinning-disc", size=(FULL, 3.1), kind="apparatus",
        alt="A glass of liquid. A rod hangs into it from a motor. Its lower end is a sleeve that does not conduct, with a metal disc in the middle of the lower face. Arrows show the water: it comes up "
            "along the axis to the disc and flows outward to both sides along the face. A round arrow at the rod shows that it turns.")
def disc(c):
    page(c, FULL, 3.1)
    m = 5.2
    liquid(c, 1.4, 0.5, 9.0, 4.9)
    vessel(c, 1.4, 0.5, 9.0, 5.7)
    c.rounded_rect(m - 0.9, 6.55, m + 0.9, 7.55, 0.12, color="ink", width=1.0, fill=tint(METAL, 0.7))
    c.text((m, 7.05), STRUT + "motor")
    c.path([(m - 0.22, 4.4), (m + 0.22, 4.4), (m + 0.22, 6.55), (m - 0.22, 6.55)], closed=True, color="ink", width=0.8, fill=tint(METAL, 0.4))
    c.path([(m - 1.3, 3.1), (m + 1.3, 3.1), (m + 1.3, 4.45), (m - 1.3, 4.45)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(m - 0.55, 3.1), (m + 0.55, 3.1), (m + 0.55, 3.38), (m - 0.55, 3.38)], closed=True, color="ink", width=0.8, fill=METAL)
    c.segment((m, 3.38), (m, 4.4), color="ink", width=1.2)
    c.path([(m + 0.75 * a, 5.75 + 0.2 * b) for a, b in ((-0.8, 0.5), (-1, 0), (-0.6, -0.75), (0, -1), (0.6, -0.75), (1, 0), (0.8, 0.5))], color="ink", width=1.3, arrow="->", smooth=True, layer=MARK)
    c.arrow((m, 0.8), (m, 2.8), color=WATER, width=2.0)
    for s in (-1, 1):
        c.path([(m + 0.45 * s, 0.9), (m + 0.5 * s, 1.9), (m + 0.9 * s, 2.6), (m + 1.7 * s, 2.82), (m + 2.9 * s, 2.86)], color=WATER, width=1.7, arrow="->", smooth=True)
    for y, words, target in ((5.6, "rod", (m + 0.24, 5.3)), (4.0, "sleeve, does not conduct", (m + 1.32, 3.95)), (3.35, "metal disc", (m + 0.5, 3.24))):
        c.segment((9.45, y), target, color="muted", width=0.7)
        c.text((9.55, y), STRUT + words, pos="right", gap=0)
    c.text((9.55, 2.2), STRUT + "blue: the way", pos="right", gap=0, color="mutedtext")
    c.text((9.55, 1.75), STRUT + "of the water", pos="right", gap=0, color="mutedtext")
