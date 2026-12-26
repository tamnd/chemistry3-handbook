"""I2, Chapter 10, fig:stb-copper-soil. One molecule of a grass, iron and its rivals, after Schenkeveld and others 2014. A model without a scale:
the sizes and distances say nothing."""
from _i2 import STRUT, page

from chb.figlib import FULL, figure, tint

H = 2.5
IRON, COPPER, REST, HAND = "#C2410C", "#0F6868", "#64748B", "#1D4ED8"


def claw(c, x, y, s=1.0):
    """A molecule that can go round a metal ion: an open bow with six ends."""
    import math
    pts = [(x + s * 0.95 * math.cos(math.radians(a)), y + s * 0.95 * math.sin(math.radians(a))) for a in range(-150, 151, 6)]
    c.path(pts, color=HAND, width=2.4)
    for a in range(-150, 151, 60):
        p, q = (x + s * 0.95 * math.cos(math.radians(a)), y + s * 0.95 * math.sin(math.radians(a))), (x + s * 0.62 * math.cos(math.radians(a)), y + s * 0.62 * math.sin(math.radians(a)))
        c.segment(p, q, color=HAND, width=1.6)
        c.circle(q, 0.09, fill=HAND, color=HAND, width=0.6)


def metal(c, x, y, words, hue, r=0.48):
    c.circle((x, y), r, fill=tint(hue, 0.75), color=hue, width=1.2)
    c.label((x, y), rf"\mathrm{{{words}}}", pos="center", gap=0, color=hue, size="footnotesize", tick=True)


@figure("i2-10-copper-in-soil", size=(FULL, H), aspect="auto", kind="drawing",
        alt="In the middle an open claw, the molecule of the grass. On its left stands an iron(III) ion. On its right stands a copper(II) ion, and "
            "smaller behind it nickel(II), zinc(II), cobalt(II) and manganese(II).")
def soil(c):
    page(c, FULL, H)
    claw(c, 5.9, 3.1)
    c.text((5.9, 1.6), STRUT + "one molecule", gap=0, color=HAND)
    c.text((5.9, 5.2), STRUT + "for one metal at a time", gap=0, color="mutedtext")
    metal(c, 1.9, 3.1, "Fe^{3+}", IRON, 0.6)
    c.arrow((2.65, 3.1), (4.7, 3.1), color=IRON, width=2.0)
    c.text((1.9, 1.6), STRUT + "what the grass needs", gap=0, color=IRON)
    metal(c, 9.0, 3.1, "Cu^{2+}", COPPER, 0.6)
    c.arrow((8.25, 3.1), (7.1, 3.1), color=COPPER, width=2.6)
    c.text((9.0, 1.6), STRUT + "the strongest rival", gap=0, color=COPPER)
    for k, m in enumerate(("Ni", "Zn", "Co", "Mn")):
        metal(c, 11.0 + 1.25 * (k % 2), 3.75 - 1.3 * (k // 2), f"{m}^{{2+}}", REST, 0.46)
    c.text((11.65, 5.2), STRUT + "other rivals", gap=0, color=REST)
