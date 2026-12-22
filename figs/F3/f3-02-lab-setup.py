"""F3, Chapter 2, fig:usi-lab-setup. Two ways to fix a private unit: ten thumbs along a ruler, and a cup on a scale."""

from _f3_02 import GOOD, POINT, tint
from _f3_02_lab import PAN, RUN
from _f3_04 import kitchen_scale

from chb.figlib import FULL, figure

TEN, FULL_CUP = RUN["A"]["ten"], RUN["A"]["full"][2]
assert (TEN, PAN["A"], FULL_CUP) == (201, 341, 571)
MM = 0.055                                               # units of the drawing for 1 mm


@figure("f3-02-lab-setup", size=(FULL, 2.1), kind="apparatus",
        alt="Left: ten thumbs in a row, seen from above, begin at the zero mark of a ruler and end at 201 millimetres. Right: the same cup twice on a "
            "kitchen scale. Empty it shows 341 grams, and full of water to a line it shows 571 grams.")
def lab_setup(c):
    w = TEN * MM / 10
    c.polygon([(-0.35, 0), (230 * MM, 0), (230 * MM, 1.5), (-0.35, 1.5)], width=0.9, fill="white")
    for mm in range(0, 221, 5):
        c.segment((mm * MM, 1.5), (mm * MM, 1.5 - (0.5 if mm % 10 == 0 else 0.28)), width=0.6)
        if mm % 50 == 0:
            c.text((mm * MM, 0.55), f"{mm // 10}", pos="center", size="footnotesize")
    c.text((222 * MM, 0.55), "cm", pos="center", size="footnotesize")
    for k in range(10):                                  # a thumb: a round tip at the top, a nail, and it goes on below the ruler's far side
        x, colour = k * w, GOOD if k % 2 else POINT
        c.path([(x + 0.04, 1.65), (x + 0.04, 3.7), (x + 0.12, 4.1), (x + w / 2, 4.35), (x + w - 0.12, 4.1), (x + w - 0.04, 3.7), (x + w - 0.04, 1.65)],
               color=colour, width=0.9, fill=tint(colour, 0.85))
        c.polygon([(x + 0.25, 3.2), (x + w - 0.25, 3.2), (x + w - 0.27, 4.0), (x + 0.27, 4.0)], color=colour, width=0.6, fill="white")
        c.text((x + w / 2, 2.3), str(k + 1), pos="center", size="footnotesize", color=colour)
    c.arrow((TEN * MM, 5.3), (TEN * MM, 1.55), color=POINT, width=1.2)
    c.text((TEN * MM, 5.7), f"{TEN} mm", pos="center", color=POINT)
    for x, mass in ((17.6, PAN["A"]), (24.8, FULL_CUP)):
        top = kitchen_scale(c, x, 0, f"{mass} g", w=5.8)
        if mass == FULL_CUP:
            c.polygon([(x - 1.12, top + 0.06), (x + 1.12, top + 0.06), (x + 1.3, top + 1.9), (x - 1.3, top + 1.9)], color=None, fill=tint(GOOD, 0.6))
        c.path([(x - 1.35, top + 2.4), (x - 1.1, top + 0.05), (x + 1.1, top + 0.05), (x + 1.35, top + 2.4)], width=1.2)
        c.segment((x + 0.7, top + 1.9), (x + 1.3, top + 1.9), color=POINT, width=1.4)
        c.text((x, top + 3.0), "full to the line" if mass == FULL_CUP else "empty", pos="center")
    c.text((5 * w, -0.8), "(a) ten thumbs of person A", pos="center")
    c.text((21.2, -0.8), "(b) one cup, weighed twice", pos="center")
