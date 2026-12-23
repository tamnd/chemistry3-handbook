"""S2, Chapter 8, fig:six-needles-and-broken-ones. Snow that is no perfect star."""

from _s2 import CM, Art, box, page
from _s2_08 import NIGHT, NIGHT_LINE, flake, hexagon

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-needles-and-broken-ones", size=(FULL, 2.5), kind="drawing",
        alt="Three dark cards. A: five thin needles of ice. B: a plate of ice with six corners. C: a star of ice with four arms, and one of "
            "the four is short. Two arms are missing.")
def needles_and_broken_ones(c):
    page(c, FULL, 2.5)
    h = CM * 2.5 - 0.05
    out = []
    for k in range(3):
        x = 0.05 + 4.54 * k
        Art(c).shape(box(x, 0.05, x + 4.28, h, 0.3), NIGHT, NIGHT_LINE, 1.0)
        c.text((x + 0.45, h - 0.5), rf"\textbf{{{'ABC'[k]}}}", size="LARGE", color="white")
        out.append(Art(c, (x + 2.14, h / 2 - 0.1)))
    for x, y, t, n in ((-0.9, 0.3, 70, 1.5), (0.3, 1.0, 25, 1.3), (0.7, -0.3, 100, 1.5), (-0.3, -1.0, 10, 1.4), (-0.1, 0.1, 140, 1.2)):
        out[0].sub((x, y), 1.0, t).shape(box(-n, -0.08, n, 0.08, 0.05), "#FFFFFF", "#4F9FC4", 1.0)
    hexagon(out[1], 1.6)
    flake(out[2], [(0.0, 1.05, 0.2, 0.45), (1.05, 1.45, 0.18, 0.36), (1.45, 1.85, 0.16, 0.0)], lost=(1, 2), k={4: 0.62}, plate=0.5)
