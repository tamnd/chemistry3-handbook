"""A3, Chapter 1, fig:ins-open. A spectrophotometer from above, without its lid: lamp, slit, grating, slit, cup, detector."""

import math

from _a3 import STRUT, page, tint
from _a3_01 import BODY, WATER, lamp
from chb.figlib import FULL, figure

COLOURS = "real"
VIOLET, GREEN, RED = "#7C3AED", "#16A34A", "#DC2626"


def slit(c, x, y, angle, half=0.75, gap=0.1):
    """Two walls with a gap between them. angle is the direction of the walls in degrees."""
    u = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    for s in (-1, 1):
        c.segment((x + s * gap * u[0], y + s * gap * u[1]), (x + s * half * u[0], y + s * half * u[1]), color=BODY, width=3.0)


@figure("a3-01-open-spectrophotometer", size=(FULL, 2.75), kind="apparatus",
        alt="An open box from above. A lamp at the lower left sends white light through a first slit to a grating at the upper right. The grating sends "
            "red, green and violet light down to the right in three directions, with violet the farthest to the right. Only the green one goes through a second slit, then through a cup and "
            "into a detector at the lower right. A round arrow at the grating shows that it can turn.")
def inside(c):
    page(c, FULL, 2.75)
    c.rounded_rect(0.1, 0.1, 13.36, 6.9, 0.2, color=BODY, width=1.6, fill="#F7F8FA")
    g = (6.3, 5.55)
    c.polygon([(1.3, 1.55), (2.82, 2.42), (2.94, 2.22)], fill="#FFF3BF", color="#FFF3BF", width=0.2)
    c.polygon([(2.8, 2.45), (6.0, 5.5), (6.35, 5.2), (2.95, 2.2)], fill="#FFF3BF", color="#E9D98A", width=0.4)
    lamp(c, 1.15, 1.5, 0.34)
    c.text((1.15, 0.6), STRUT + "lamp")
    slit(c, 2.88, 2.32, 135)
    c.text((1.75, 3.35), STRUT + "first slit")
    c.polygon([(g[0] - 0.95, g[1] - 0.1), (g[0] + 0.95, g[1] - 0.1), (g[0] + 0.95, g[1] + 0.2), (g[0] - 0.95, g[1] + 0.2)], fill="#D1D5DB", color=BODY, width=1.2)
    for k in range(16):
        x = g[0] - 0.88 + 0.1173 * k
        c.segment((x, g[1] - 0.1), (x, g[1] + 0.02), color=BODY, width=0.5)
    c.arc((g[0], g[1] + 0.05), 1.3, 20, 60, color=BODY, width=1.0)
    c.arrow((g[0] + 1.3 * math.cos(math.radians(22)), g[1] + 0.05 + 1.3 * math.sin(math.radians(22))), (g[0] + 1.32, g[1] + 0.28), color=BODY, width=1.0)
    c.text((7.75, 5.9), STRUT + "grating, it can turn", pos="right", gap=0)
    s = (8.3, 2.9)
    for ink, end in ((VIOLET, (8.63, 3.22)), (RED, (7.54, 2.37))):
        c.segment((g[0], g[1] - 0.1), end, color=ink, width=1.8)
    c.segment((g[0], g[1] - 0.1), s, color=GREEN, width=2.2)
    a = math.degrees(math.atan2(s[1] - g[1] + 0.1, s[0] - g[0]))
    slit(c, *s, a + 90, half=1.25)
    c.text((9.5, 3.95), STRUT + "second slit", pos="right", gap=0)
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    n = (-u[1], u[0])
    end = (s[0] + 2.35 * u[0], s[1] + 2.35 * u[1])
    c.segment(s, end, color=GREEN, width=2.2)
    m = (s[0] + 1.25 * u[0], s[1] + 1.25 * u[1])
    box = [(m[0] + i * 0.38 * u[0] + j * 0.38 * n[0], m[1] + i * 0.38 * u[1] + j * 0.38 * n[1]) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.polygon(box, fill=WATER, color="#5B6472", width=1.4, opacity=0.8)
    c.text((m[0] + 0.75, m[1] + 0.1), STRUT + "cup with the sample", pos="right", gap=0)
    d = [(end[0] + i * u[0] + j * n[0], end[1] + i * u[1] + j * n[1]) for i, j in ((0, -0.5), (0.25, -0.5), (0.25, 0.5), (0, 0.5))]
    c.polygon(d, fill=tint("#0F6868", 0.45), color="#0F6868", width=1.2)
    c.text((end[0] + 0.85, end[1] + 0.05), STRUT + "detector", pos="right", gap=0)
