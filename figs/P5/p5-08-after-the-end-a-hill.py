"""P5, Chapter 8, fig:fcp-after-the-end. The measured spectrum of iodine vapour from 520 to 480 nm and the end of the ladder."""

from _p5_08 import BACK, FULL, GREY, JUMP, Frame, W, above, axes, colours, figure, page, say, says, tint
from _p5_iodine import END, seen

H = 3.1


@figure("p5-08-after-the-end-a-hill", size=(FULL, H), kind="spectrum",
        alt="The measured absorption of iodine vapour from 520 to 480 nanometres. On the left are teeth that get closer and smaller until they are gone near 505 nanometres. A dashed line at 498.9 nanometres marks the end of the ladder. To its right the curve goes on without steps and falls slowly.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (1e7 / 520, 1e7 / 480), (0, 4.4), (1.0, 1.45, 13.1, 6.85))
    nm, s = seen(480, 520)
    c.path([f(1e7 / a, 1e18 * b) for a, b in zip(nm[::-1], s[::-1], strict=True)], width=1.0)
    axes(c, f, (19500, 20000, 20500), (0, 1, 2, 3, 4))
    colours(c, f, 1.30, 1.42)
    above(c, f, (520, 510, 500, 490, 480))
    x, y = f(END, 0)
    c.polygon([(x, y), (13.1, y), (13.1, 6.85), (x, 6.85)], color=None, width=0, fill=tint(GREY, 0.9), layer=BACK)
    c.segment((x, y), (x, 6.85), color=JUMP, width=1.2, dash="dashed")
    say(c, x - 0.12, 2.35, "end of the ladder, 498.9 nm", pos="left", color=JUMP)
    say(c, x + 0.2, 6.3, "the two atoms fly apart:")
    say(c, x + 0.2, 5.88, "each energy is possible")
    say(c, 5.0, 6.3, "levels: a row of bands", pos="center")
    say(c, 1.0, 0.35, "absorption cross-section in 10⁻¹⁸ cm²", color="mutedtext")
    say(c, 13.1, 0.72, "wavenumber in cm⁻¹", pos="left", color="mutedtext")
    says(c, W - 0.36, 0.3, "measured at 295 K")
