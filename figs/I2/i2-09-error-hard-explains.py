"""I2, Chapter 9, fig:hsb-circle. Two sentences that lean on each other, and the way out."""

import math

from _i2_09 import HARD, METAL, STRUT, page, tint

from chb.figlib import FULL, figure


@figure("i2-09-error-hard-explains", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Left, two boxes with arrows that go round: it holds iodide, because it is soft; it is soft, because it holds iodide. Right, a box with the words charge, size, loose "
            "cloud, heat, and an arrow from it to a box it holds iodide.")
def circle(c):
    page(c, FULL, 2.15)

    def box(x, y, w, lines, hue=METAL, fill="white"):
        h = 0.46 * len(lines) + 0.28
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, color=hue, width=1.1, fill=fill)
        for k, line in enumerate(lines):
            c.text((x, y + 0.23 * (len(lines) - 1) - 0.46 * k), STRUT + line, gap=0)
    c.text((3.2, 5.1), STRUT + r"\textbf{a circle}", gap=0)
    box(3.2, 4.05, 3.3, ("it holds iodide",))
    box(3.2, 1.15, 3.3, ("it is soft",))
    for a, b in ((-58, 58), (122, 238)):
        pts = [(3.2 + 1.75 * math.cos(math.radians(t)), 2.6 + 1.28 * math.sin(math.radians(t))) for t in [a + (b - a) * j / 30 for j in range(31)]]
        c.path(pts, width=1.4, arrow="->")
    c.text((1.3, 2.6), STRUT + "because", pos="left", gap=0, color="mutedtext")
    c.text((5.1, 2.6), STRUT + "because", pos="right", gap=0, color="mutedtext")
    c.segment((6.35, 0.4), (6.35, 5.2), color="light", width=0.9)
    c.text((10.0, 5.1), STRUT + r"\textbf{the way out}", gap=0)
    box(10.0, 4.05, 3.3, ("it holds iodide",))
    c.arrow((10.0, 2.2), (10.0, 3.6), color=HARD, width=1.8)
    c.text((10.2, 2.9), STRUT + "because", pos="right", gap=0, color=HARD)
    box(10.0, 1.4, 5.4, ("charge, size, loose cloud, heat:", "measured without any halide"), HARD, tint(HARD, 0.86))
