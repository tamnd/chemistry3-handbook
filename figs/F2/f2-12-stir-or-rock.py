"""F2, Chapter 12, fig:nbk-stir-or-rock. The two laboratories: the same written method, and the line that neither of them had."""

import math

from _f2_12 import ASK, OK, STEEL, WATER, page, said

from chb.figlib import FULL, figure, tint

TISSUE = "#B8646B"


def label(c, x, y, a, b):
    c.text((x, y), r"\strut\textbf{" + a + "}", gap=0, size="footnotesize")
    said(c, x, y - 0.4, b, pos="center")


@figure("f2-12-stir-or-rock", size=(FULL, 5.9 / 2.54), kind="drawing",
        alt="In the middle one sheet with the title The method and seven lines. The fifth line is empty and marked: how hard to stir, not written. On the left, "
            "Boston: a flask on a stirring plate with a turning bar in it, and a deep hollow in the liquid. On the right, Berkeley: a closed flask that lies on a plate that turns "
            "slowly. An arrow goes from the sheet to each side. Below: the two results do not agree.")
def stir_or_rock(c):
    c.view(0, 13.4, 0, 5.9)
    # the sheet
    line = page(c, 5.0, 0.95, 8.4, 5.7, step=0.46, first=0.42)
    c.text((6.7, line(0)), r"\strut\textbf{The method}", gap=0, size="footnotesize")
    for i, w in enumerate([2.6, 2.9, 2.4, None, 2.8, 2.2]):
        if w:
            c.segment((5.25, line(i + 1.5)), (5.25 + w, line(i + 1.5)), color=tint("ink", 0.55), width=1.6)
    c.rounded_rect(5.12, line(5) + 0.0, 8.28, line(4) + 0.02, 0.05, fill="white", color=ASK, width=1.1)
    said(c, 6.7, (line(4) + line(5)) / 2, "how hard to stir?", color=ASK, pos="center")
    said(c, 6.7, line(8) + 0.1, "both had this sheet", pos="center")
    # Boston: a flask with a bar
    c.rounded_rect(0.9, 1.45, 3.7, 1.95, 0.08, fill=tint(STEEL, 0.45), width=0.9)
    c.circle((3.25, 1.7), 0.12, fill="white", width=0.7)
    pts = [(1.95, 4.45), (1.95, 3.7), (1.15, 2.1), (1.15, 1.97), (3.45, 1.97), (3.45, 2.1), (2.65, 3.7), (2.65, 4.45)]
    c.polygon([(1.17, 1.99), (3.43, 1.99), (3.43, 2.1), (2.87, 3.22), (2.62, 3.05), (2.3, 2.45), (1.98, 3.05), (1.73, 3.22), (1.17, 2.1)], fill=tint(WATER, 0.6), color=None)
    c.path(pts, width=1.1)
    c.rounded_rect(1.85, 2.06, 2.75, 2.22, 0.07, fill="white", width=0.9)
    for x, y in [(1.5, 2.35), (1.75, 2.75), (3.05, 2.4), (2.85, 2.85), (1.6, 2.5), (2.95, 2.62), (3.2, 2.2), (1.4, 2.15)]:
        c.circle((x, y), 0.055, fill=TISSUE, color=None)
    for a in (200, 20):
        c.path([(2.3 + 0.75 * math.cos(math.radians(a + t)), 2.42 + 0.16 * math.sin(math.radians(a + t))) for t in range(0, 131, 10)], color=ASK, width=1.3, arrow="->")
    label(c, 2.3, 5.45, "Boston", "a stirring bar, hard")
    # Berkeley: a flask on a plate that turns
    c.polygon([(10.5, 1.45), (11.7, 1.45), (11.5, 2.2), (10.7, 2.2)], fill=tint(STEEL, 0.45), width=0.9)
    c.rounded_rect(9.5, 2.2, 12.7, 2.38, 0.05, fill=tint(STEEL, 0.3), width=0.9)
    c.rounded_rect(9.95, 2.4, 11.9, 3.35, 0.14, fill="white", width=1.1)
    c.polygon([(9.98, 2.43), (11.87, 2.43), (11.87, 2.82), (9.98, 2.82)], fill=tint(WATER, 0.6), color=None)
    c.rounded_rect(11.9, 2.72, 12.35, 3.18, 0.05, fill=STEEL, width=0.8)
    for x, y in [(10.25, 2.55), (10.65, 2.62), (11.1, 2.53), (11.5, 2.62)]:
        c.circle((x, y), 0.1, fill=TISSUE, color=None)
    c.path([(11.1 + 1.35 * math.cos(math.radians(t)), 3.75 + 0.2 * math.sin(math.radians(t))) for t in range(200, 341, 10)], color=OK, width=1.3, arrow="->")
    label(c, 11.1, 5.45, "Berkeley", "a turning plate, gently, longer")
    for a, b in ((4.8, 3.95), (8.6, 9.3)):
        c.arrow((a, 2.7), (b, 2.7), width=1.2)
    c.rounded_rect(0.6, 0.12, 12.8, 0.68, 0.1, fill=tint(ASK, 0.88), color=None)
    said(c, 6.7, 0.4, "The two results did not agree, and neither side could see why.", pos="center")
