"""A1, Chapter 7, fig:edt-three-views. Hard water: a clear glass, the ions in it, and pCa."""

import math

from _a1_07 import CA, GREY, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
C = 0.00250
ch.conserved({"Ca^2+": 1, "HCO3-": 2}, {"Ca^2+": 1, "HCO3-": 2})
assert f"{-math.log10(C):.2f}" == "2.60" and round(55.3 / C, -3) == 22000


@figure("a1-07-three-views-hard-water", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three views. What you see: a glass of clear water. What swims in it: four calcium ions and eight hydrogencarbonate ions. What a chemist writes: 2.50 millimoles per litre of calcium, pCa 2.60, "
            "and one calcium ion on 22,000 water molecules.")
def views(c):
    page(c, FULL, 2.7)
    y0, y1 = 0.25, 5.95
    for x0, x1, head in ((0.1, 3.45, "What you see"), (3.7, 8.8, "What swims in it"), (9.05, 13.36, "What a chemist writes")):
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="#9AA3AF", width=0.8)
        c.text(((x0 + x1) / 2, y1 + 0.38), STRUT + head)
    c.polygon([(0.93, 1.5), (2.63, 1.5), (2.85, 4.1), (0.71, 4.1)], fill="#EAF4FB", color=None)
    c.segment((0.71, 4.1), (2.85, 4.1), color="#8FB3CC", width=1.0)
    c.path([(0.63, 5.0), (0.92, 1.42), (2.64, 1.42), (2.93, 5.0)], color="#5B6472", width=1.5)
    c.text((1.78, 0.75), STRUT + "clear", color="mutedtext")
    for x, y in ((4.6, 5.2), (7.5, 4.05), (5.35, 2.7), (7.6, 1.2)):
        c.circle((x, y), 0.4, n=40, fill=tint(CA, 0.7), color=CA, width=1.2)
        c.label((x, y), ch.tex("Ca^2+"), pos="center", size="footnotesize", gap=0, color=CA)
    for x, y in ((6.2, 5.0), (4.6, 3.75), (7.95, 5.3), (6.3, 3.6), (4.55, 1.35), (6.1, 1.0), (7.95, 2.75), (6.55, 2.2)):
        c.circle((x, y), 0.56, n=40, fill=tint(GREY, 0.88), color=GREY, width=0.9)
        c.label((x, y), ch.tex("HCO3-"), pos="center", size="footnotesize", gap=0, color="mutedtext")
    x = 11.2
    c.label((x, 5.2), "[" + ch.tex("Ca^2+") + "] = 2.50", pos="center", gap=0, color=CA)
    c.text((x, 4.65), STRUT + "mmol/L", color="mutedtext")
    c.arrow((x, 4.2), (x, 3.6), width=1.2)
    c.text((x, 3.2), STRUT + "pCa = 2.60", color=CA)
    c.segment((9.5, 2.65), (12.9, 2.65), color="#9AA3AF", width=0.6)
    c.text((x, 2.1), STRUT + "one calcium ion")
    c.text((x, 1.55), STRUT + "for 22,000 molecules")
    c.text((x, 1.0), STRUT + "of water")
