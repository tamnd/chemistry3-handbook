"""B2, Chapter 4, fig:nad-two-trays. NAD+ and NADP+ as building sets."""

import math

from _b2_04 import ELECTRON, GREY, PHOSPHATE, lines, page, ring, say, tint
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-04-two-trays", size=(FULL, H), kind="drawing",
        alt="Two rows of building blocks. Each row: a hexagon, the working ring, on a pentagon, a sugar; two purple discs, the phosphates; another "
            "pentagon, a sugar, with two joined rings on it, adenine. In the lower row, NADP plus, one more purple disc hangs below the second "
            "sugar.")
def draw(c):
    page(c, FULL, H)
    def sugar(x, y, r=0.5):
        c.polygon([(x + r * math.cos(math.radians(90 + 72 * k)), y + r * math.sin(math.radians(90 + 72 * k))) for k in range(5)], fill=tint(GREY, 0.85), color=GREY, width=1.2)
    for y, name, more in ((5.3, r"$\mathrm{NAD^+}$", False), (1.75, r"$\mathrm{NADP^+}$", True)):
        say(c, 0.3, y, name, "right")
        a, p1, p2, b = 3.6, 5.5, 6.75, 8.65
        c.segment((a, y), (b, y), width=1.4)
        for x, up in ((a, 1.15), (b, 1.15)):
            c.segment((x, y), (x, y + up), width=1.4)
            sugar(x, y)
        for x in (p1, p2):
            c.circle((x, y), 0.36, fill=PHOSPHATE, color=PHOSPHATE)
            c.text((x, y), r"\textbf{P}", color="white", gap=0)
        ring(c, a, y + 1.2, 0.5)
        pts = [(b + 0.48 * math.cos(math.radians(90 + 60 * k)), y + 1.2 + 0.48 * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
        c.polygon(pts, fill="#CCFBF1", color="#0F6868", width=1.4)
        c.polygon([pts[5], (b + 0.95, y + 1.55), (b + 1.2, y + 1.2), (b + 0.95, y + 0.85), pts[4]], fill="#CCFBF1", color="#0F6868", width=1.4)
        if more:
            c.segment((b + 0.35, y - 0.35), (b + 0.95, y - 0.85), width=1.4)
            c.circle((b + 1.15, y - 1.0), 0.36, fill=PHOSPHATE, color=PHOSPHATE)
            c.text((b + 1.15, y - 1.0), r"\textbf{P}", color="white", gap=0)
            lines(c, b + 1.75, y - 0.75, ("the label for", "the enzymes"), "right", PHOSPHATE)
        say(c, a - 0.7, y + 1.2, "working ring", "left", ELECTRON)
        say(c, b + 1.45, y + 1.2, "adenine", "right", "#0F6868")
        if not more:
            say(c, a, y - 0.8, "sugar", color="mutedtext")
            say(c, (p1 + p2) / 2, y - 0.8, "phosphates", color="mutedtext")
            say(c, b, y - 0.8, "sugar", color="mutedtext")
