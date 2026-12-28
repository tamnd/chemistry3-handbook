"""Two layers of product with their thickness and their coefficient, for a problem."""

from _m2_making import *


@figure("m2-12-problem-two-layers", size=(3.96, 2.1), aspect="auto", kind="drawing",
        alt="Between a solid A on the left and a solid B on the right there are two layers. The first is 6.0 micrometres thick with the coefficient 1.2 times ten to the minus 14 square metres per second. The second is 2.0 micrometres thick with the coefficient 1.0 times ten to the minus 15 square metres per second.")
def two(c):
    page(c, 3.96, 2.1)
    y0, y1, a, k = 1.5, 3.9, 1.3, 0.92
    b, d = a + 6 * k, a + 8 * k
    block(c, 0.2, y0, a, y1, MGO)
    block(c, a, y0, b, y1, SPI, 0.86)
    block(c, b, y0, d, y1, ROSE, 0.80)
    block(c, d, y0, 9.85, y1, ALO)
    for x in (a, b, d):
        c.segment((x, y0), (x, y1), color=EDGE, width=1.0)
    words(c, 0.75, 2.7, "A")
    words(c, (d + 9.85) / 2, 2.7, "B")
    for p, q, t in ((a, b, "6.0 µm"), (b, d, "2.0 µm")):
        c.segment((p + 0.04, 1.15), (q - 0.04, 1.15), color="ink", width=1.3)
        for z in (p + 0.04, q - 0.04):
            c.segment((z, 1.03), (z, 1.27), color="ink", width=1.3)
        words(c, (p + q) / 2, 0.75, t)
    c.text(((a + b) / 2, 4.3), r"$D = 1.2 \times 10^{-14}$ m²/s", color=SPI)
    c.text((9.85, 4.85), r"$D = 1.0 \times 10^{-15}$ m²/s", color=ROSE, pos="left", gap=0)
    c.segment(((b + d) / 2, 4.6), ((b + d) / 2, 3.95), color=ROSE, width=1.0)
    note(c, 0.2, 0.25, "numbers invented", "right")
