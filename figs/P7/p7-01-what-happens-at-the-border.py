"""P7, Chapter 1, fig:mob-what-happens-at-the-border. Zinc leaves two electrons behind, copper hands two to hydrogen ions."""

from _p7 import CATION, COPPER, ELECTRON, STRUT, WATER, ZINC, electron, ion, page, tint

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"


@figure("p7-01-what-happens-at-the-border", size=(FULL, 2.6), kind="particles",
        alt="Two borders between metal and liquid. Left: the zinc strip is a wall of grey balls. One zinc atom has gone into "
            "the liquid as an ion with two plus signs, and two electrons go up in the metal to the wire. Right: the copper "
            "strip. Two electrons come to the surface in the metal and meet two hydrogen ions there, and a molecule of "
            "hydrogen goes away.")
def border(c):
    page(c, FULL, 2.6)
    r = 0.36
    y0, y1 = 1.15, 5.5
    c.path([(2.3, y0), (6.35, y0), (6.35, y1), (2.3, y1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.path([(7.1, y0), (11.15, y0), (11.15, y1), (7.1, y1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    for k in range(6):
        for j in range(3):
            y = y0 + r + 0.724 * k
            if not (j == 2 and k == 2):
                c.circle((0.45 + r + 0.7 * j - 0.1, y), r, color="ink", width=0.5, fill=tint(ZINC, 0.35), layer=BACK)
            c.circle((11.15 + r + 0.7 * j, y), r, color="ink", width=0.5, fill=tint(COPPER, 0.35), layer=BACK)
    gone = y0 + r + 0.724 * 2
    c.circle((2.12 - 0.01, gone), r - 0.02, color="muted", width=0.6, dash="dashed", fill="white", layer=BACK)
    c.arrow((2.55, gone), (3.5, gone), width=1.0)
    c.circle((3.98, gone), 0.4, color=CATION, width=0.9, fill=tint(CATION, 0.85), layer=MARK)
    c.label((3.98, gone), r"2+", pos="center", color=CATION)
    c.label((4.45, gone), r"\mathrm{Zn^{2+}}", pos="right")
    for x in (0.95, 1.45):
        electron(c, x, 3.35, 0.15)
        c.arrow((x, 3.55), (x, 4.7), color=ELECTRON, width=1.1)
    c.text((2.55, 4.6), STRUT + "two electrons", pos="right", gap=0)
    c.text((2.55, 4.15), STRUT + "stay behind", pos="right", gap=0)
    # the copper side
    for y in (3.4, 2.68):
        electron(c, 11.52, y, 0.15)
        c.arrow((13.1, y), (11.75, y), color=ELECTRON, width=1.1)
        ion(c, 10.92, y, 1, 0.21)
        c.label((10.65, y), r"\mathrm{H^+}", pos="left")
    for x in (8.0, 8.32):
        c.circle((x, 1.9), 0.21, width=0.7, fill="white", layer=MARK)
    c.label((8.16, 2.15), r"\mathrm{H_2}", pos="above")
    c.arrow((9.85, 2.45), (8.75, 1.98), width=1.0)
    c.text((7.25, 4.85), STRUT + "two electrons come,", pos="right", gap=0)
    c.text((7.25, 4.4), STRUT + "two plus charges go", pos="right", gap=0)
    c.text((1.4, y1), STRUT + "zinc", pos="above", gap=2)
    c.text((12.2, y1), STRUT + "copper", pos="above", gap=2)
    c.label((3.4, 0.55), r"\mathrm{Zn \to Zn^{2+} + 2\,e^-}", pos="center")
    c.label((10.1, 0.55), r"\mathrm{2\,H^+ + 2\,e^- \to H_2}", pos="center")
