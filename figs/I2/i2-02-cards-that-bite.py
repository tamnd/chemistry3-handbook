"""I2, Chapter 2, fig:lig-strips. The sheet of the paper lab: a cross with marks at 4.0 cm and three strips. The print is half the size."""

from _i2_02 import HUE, metal, page, tint

from chb.figlib import FULL, figure

SCALE = 0.52
STRIPS = (("short", 4.4, "#C2410C", "carbonate"), ("middle", 5.25, "#2563EB", "ethane-1,2-diamine"), ("long", 6.0, "#15803D", "acetylacetonate"))


@figure("i2-02-cards-that-bite", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left a cross of two lines at right angles with M in the middle and a mark on each arm, 4.0 cm from the middle. Right three strips of paper with two "
            "dots each. From dot to dot it is 4.4 cm on the short strip, 5.25 cm on the middle one and 6.0 cm on the long one.")
def cards_that_bite(c):
    page(c, FULL, 2.2)
    o, r = (2.95, 2.8), 4.0 * SCALE
    c.segment((o[0] - r - 0.45, o[1]), (o[0] + r + 0.45, o[1]), width=1.1)
    c.segment((o[0], o[1] - r - 0.45), (o[0], o[1] + r + 0.45), width=1.1)
    for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        p = (o[0] + r * u, o[1] + r * v)
        c.segment((p[0] - 0.14 * abs(v), p[1] - 0.14 * abs(u)), (p[0] + 0.14 * abs(v), p[1] + 0.14 * abs(u)), width=2.0)
    metal(c, o, "M", 0.3)
    c.text((o[0] + r / 2 + 0.2, o[1] - 0.32), r"\strut 4.0 cm", gap=0, size="footnotesize")
    for k, (name, apart, hue, stands) in enumerate(STRIPS):
        y, x, long, half = 4.55 - 1.75 * k, 8.0, 8 * SCALE, SCALE / 2
        c.rounded_rect(x, y - half, x + long, y + half, 0.03, color=hue, width=1.0, fill=tint(hue, 0.86))
        mid = x + long / 2
        for s in (-1, 1):
            c.point((mid + s * apart * SCALE / 2, y), color=hue, r=2.4)
        c.segment((mid - apart * SCALE / 2 + 0.12, y), (mid + apart * SCALE / 2 - 0.12, y), color="muted", width=0.7, dash="dashed")
        c.text((mid, y + 0.5), rf"\strut {apart} cm", gap=0, size="footnotesize")
        c.text((x - 0.25, y), rf"\strut\textbf{{{name}}}", pos="left", gap=0)
        c.text((mid, y - 0.55), r"\strut " + stands, gap=0, size="footnotesize", color="mutedtext")
    assert HUE["N"] == STRIPS[1][2]
