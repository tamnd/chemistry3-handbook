"""S14, Chapter 9, fig:gec-lab-cloth. The table of the home lab while the cloth dries: probe, stand cup, closed bottle far away, two pairs of
glasses, an open window and no flame."""

import math

from _s14 import MARK, page
from _s14_09 import BAD

from chb.figlib import BACK, FULL, figure, tint

SKY, CLOTH, WOOD, GLASSY = "#7FB4D6", "#C9B27C", "#B08A57", "#9FB4C0"


def cup(c, x, y, top, foot, high, **kw):
    c.path([(x - top, y + high), (x - foot, y), (x + foot, y), (x + top, y + high)], width=1.4, **kw)


def goggles(c, x, y):
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.42 - 0.36, y - 0.25, x + s * 0.42 + 0.36, y + 0.25, 0.14, fill=tint(GLASSY, 0.6), width=1.3)
    c.path([(x - 0.78, y + 0.08), (x - 1.0, y + 0.2), (x - 1.05, y + 0.02)], width=1.3)
    c.path([(x + 0.78, y + 0.08), (x + 1.0, y + 0.2), (x + 1.05, y + 0.02)], width=1.3)


@figure("s14-09-lab-cooling-cloth", size=(FULL, 2.95), kind="apparatus",
        alt="A table in front of an open window. A metal probe lies across a wide empty cup, and the cloth around its tip hangs free over the opening. A wire goes from the "
            "probe to a display. A small cup with a saucer on it has the label alcohol, poison. Two pairs of safety glasses. A flame is crossed out. Far away on a high "
            "shelf stands the closed bottle.")
def table(c):
    page(c, FULL, 2.95)
    # the window, open
    c.polygon([(0.5, 4.5), (3.0, 4.5), (3.0, 7.2), (0.5, 7.2)], fill=tint(SKY, 0.6), width=1.4, layer=BACK)
    c.polygon([(3.0, 4.5), (3.95, 4.15), (3.95, 7.4), (3.0, 7.2)], fill=tint(SKY, 0.8), width=1.4)
    c.polygon([(3.12, 4.62), (3.83, 4.36), (3.83, 7.24), (3.12, 7.08)], width=0.7, fill="white")
    c.text((1.75, 5.85), "window open", size="small")
    # both have glasses, no flame
    goggles(c, 5.9, 6.7)
    goggles(c, 5.9, 5.95)
    c.text((5.9, 5.35), "glasses, both of you", size="small")
    c.path([(8.9 + 0.62 * u, 5.95 + 0.62 * v) for u, v in ((0, -0.55), (-0.3, -0.4), (-0.38, -0.05), (-0.18, 0.2), (-0.12, 0.65), (0.15, 0.35), (0.22, 0.1), (0.36, 0.05), (0.38, -0.25), (0.22, -0.48))],
           closed=True, smooth=True, fill=tint("#D97706", 0.4), color="#B45309", width=1.0)
    c.circle((8.9, 6.0), 0.62, color=BAD, width=2.2)
    c.segment((8.9 - 0.44, 6.44), (8.9 + 0.44, 5.56), color=BAD, width=2.2)
    c.text((8.9, 5.05), "no flame", size="small")
    # the table
    c.polygon([(0.3, 1.2), (9.7, 1.2), (9.7, 1.45), (0.3, 1.45)], fill=tint(WOOD, 0.4), width=1.0)
    # the empty cup, the probe and the cloth
    cup(c, 2.7, 1.45, 1.55, 1.2, 1.6)
    c.path([(4.15, 2.7), (4.75, 2.65), (4.7, 1.95), (3.98, 1.95)], width=1.4)
    c.segment((1.05, 3.13), (5.2, 3.13), color="#6B7280", width=3.4)
    c.rounded_rect(5.1, 2.98, 5.75, 3.28, 0.1, fill="light", width=1.0)
    c.path([(5.75, 3.13), (6.05, 3.05), (6.2, 2.7), (6.35, 2.4), (6.6, 2.25)], width=1.2, smooth=True)
    c.rounded_rect(1.35, 2.88, 2.75, 3.38, 0.12, fill=tint(CLOTH, 0.35), width=1.0)
    c.path([(2.0, 2.9), (2.1, 3.1), (2.02, 3.36)], width=0.6)
    for x in (2.55, 2.62):
        c.segment((x, 2.86), (x, 3.4), color=BAD, width=1.0)
    c.text((2.05, 3.85), "cloth on the tip", size="small", color=MARK)
    c.text((2.7, 0.8), "empty cup", size="small")
    # the display
    c.rounded_rect(6.0, 1.45, 7.3, 2.25, 0.1, fill="light", width=1.1)
    c.rounded_rect(6.15, 1.68, 7.15, 2.1, 0.04, fill="white", width=0.7)
    c.text((6.65, 1.89), "°C", size="footnotesize")
    c.text((6.5, 0.8), "thermometer", size="small")
    # the small cup with the rest of the alcohol, covered
    cup(c, 8.7, 1.45, 0.48, 0.36, 0.85, fill="white", closed=True)
    c.path([(8.02, 2.44), (8.3, 2.33), (9.1, 2.33), (9.38, 2.44)], closed=True, fill="light", width=1.0)
    c.text((8.7, 0.8), "alcohol, poison", size="small")
    c.text((8.7, 0.38), "with a saucer on it", size="footnotesize")
    # far away and high: the bottle
    for k in (0, 1):
        c.path([(10.25 + 0.2 * k + 0.1 * math.sin(1.6 * t), 0.4 + 0.25 * t) for t in range(28)], color="muted", width=0.8, smooth=True)
    c.polygon([(10.95, 3.5), (13.2, 3.5), (13.2, 3.7), (10.95, 3.7)], fill=tint(WOOD, 0.4), width=1.0)
    c.path([(11.5, 3.7), (11.5, 5.2), (11.8, 5.55), (11.8, 5.75), (12.35, 5.75), (12.35, 5.55), (12.65, 5.2), (12.65, 3.7)], closed=True, fill="white", width=1.3)
    c.rounded_rect(11.72, 5.75, 12.43, 6.2, 0.05, fill="#4B5563", width=1.0)
    c.rounded_rect(11.6, 3.95, 12.55, 4.95, 0.05, fill=tint("#D97706", 0.75), width=0.7)
    c.text((12.07, 4.62), "alcohol", size="scriptsize")
    c.text((12.07, 4.22), r"70 \%", size="footnotesize")
    c.text((12.07, 6.75), "closed", size="small", color=MARK)
    c.text((12.07, 3.05), "far away, and out", size="small", color=MARK)
    c.text((12.07, 2.62), "of reach", size="small", color=MARK)
