"""B2, Chapter 9: history 1932."""

import math

from _b2_09 import GREY, INK, METAL, NITROGEN, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("b2-09-history-1932", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="On the left three boxes with facts. Since 1904 people know an enzyme that cuts arginine into urea and ornithine. "
            "Slices of liver make urea from ammonia and carbon dioxide. Ornithine and citrulline help, and they are not used up. An "
            "arrow leads to a drawing on the right, a circle of ornithine, citrulline and arginine from which urea falls off.")
def history_1932(c):
    page(c, FULL, 2.75)
    for y, t in ((5.9, ["known since 1904: an enzyme cuts", "arginine into urea and ornithine"]), (3.75, ["slices of liver make urea", "from ammonia and CO₂"]),
                 (1.6, ["1932: ornithine and citrulline help,", "and citrulline is not used up"])):
        c.rounded_rect(0.25, y - 0.75, 6.0, y + 0.75, 0.15, color=METAL, width=0.9, fill=tint(GREY, 0.95))
        lines(c, 3.12, y + 0.21, t)
    c.arrow((6.2, 3.75), (7.1, 3.75), color=INK, width=1.6)
    x, y, r = 10.0, 3.65, 1.75
    for a0, a1 in ((62, -8), (-55, -128), (188, 120)):
        pts = [(x + r * math.cos(math.radians(a0 + (a1 - a0) * k / 40)), y + r * math.sin(math.radians(a0 + (a1 - a0) * k / 40))) for k in range(41)]
        c.path(pts[:-1], color=INK, width=1.5)
        c.arrow(pts[-3], pts[-1], color=INK, width=1.5)
    words(c, x, y + r, "ornithine")
    words(c, x + 1.75, y - 0.85, "citrulline")
    words(c, x - 1.75, y - 0.85, "arginine")
    c.arrow((x - 1.65, y + 0.6), (x - 2.0, y + 1.75), color=NITROGEN, width=1.5)
    words(c, x - 2.0, y + 2.05, "urea", NITROGEN)
    c.arrow((x + 2.6, y + 1.6), (x + 1.55, y + 1.05), color=NITROGEN, width=1.5)
    words(c, x + 2.5, y + 1.95, r"$\mathrm{N,\ C}$", NITROGEN)
    c.arrow((x, y - 2.7), (x, y - r - 0.1), color=NITROGEN, width=1.5)
    words(c, x + 0.25, y - 2.55, r"$\mathrm{N}$", NITROGEN, "right")
